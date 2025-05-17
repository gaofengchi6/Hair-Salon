from flask import jsonify, request, render_template
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from . import api_bp
from models.database import db
from app.appointment.appoint import appoint_obj
from app.user.user import User
from datetime import timedelta
from extensions import cache

def format_appt(row):
    '''
    Helper method to convert DB row into dict for appoint_obj
    '''
    return {
        "appointment_id": row[0],
        "status": row[1],
        "appt_date": row[3],
        "slots": row[4],
        "venue": row[5],
        "consumer_id": row[6],
        "provider_id": row[7],
        "consumer_name": row[8],
        "provider_name": row[9],
        "duration": row[10],
        "price": row[11]
    }
@api_bp.route('/login', methods=['POST'])
def api_login():
    '''
    login to use api (for admins).
    '''
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.get_by_username(username)
    if not user or not user.check_password(password):
        return jsonify({"msg": "Bad username or password"}), 401
    
    access_token = create_access_token(
        identity=str(user.id),  
        expires_delta=timedelta(hours=1)
    )
    return jsonify(response='login successful', access_token=access_token), 200

@api_bp.route('/appointments', methods=['GET'])
@cache.cached(timeout=60, query_string=True) # cache result for 60 seconds
def list_all_appointments():
    """
    Get all appointments.
    """
    print("Fetching all appointments")
    appointments = db.get_all_records("salon_appointment")
    result = [appoint_obj(**format_appt(a)).__dict__ for a in appointments]
    return jsonify(result), 200

@api_bp.route('/appointments/user/<int:user_id>', methods=['GET'])
@cache.cached(timeout=60, query_string=True) # cache result for 60 seconds
def list_user_appointments(user_id):
    """
    Get all appointments for a specific user.
    """
    user = User.get_by_id(user_id)
    if not user:
        return jsonify({"msg": "User not found"}), 404
    if user.user_type == "client":
        appointments = db.get_all_records_condition("salon_appointment", f"consumer_id = {user_id}")
    elif user.user_type == "professional":
        appointments = db.get_all_records_condition("salon_appointment", f"provider_id = {user_id}")
    result = [appoint_obj(**format_appt(a)).__dict__ for a in appointments]
    return jsonify(result), 200

@api_bp.route('/appointments/user/<int:user_id>/<int:appt_id>', methods=['GET'])
@cache.cached(timeout=60, query_string=True) # cache result for 60 seconds
def get_user_appointment(user_id, appt_id):
    """
    Get a specific appointment for a user.
    """
    print(f"Fetching appointment for specific user...")
    record_appointment = db.get_single_record("salon_appointment", "appointment_id", appt_id)
    if not record_appointment or record_appointment[6] != user_id and record_appointment[7] != user_id:
        return jsonify({"msg": "Appointment not found"}), 404
    appointment = appoint_obj(**format_appt(record_appointment)).__dict__
    return jsonify(appointment), 200

@api_bp.route('/appointments/<int:appt_id>', methods=['PUT'])
@jwt_required()
def update_appointment(appt_id):
    """
    Update an appointment.
    """
    data = request.get_json()
    user_id = int(get_jwt_identity())
    user = User.get_by_id(user_id)
    if not user or user.user_type != "admin":
        return jsonify({"msg": "Admin access required"}), 403

    appointment = db.get_single_record("salon_appointment", "appointment_id", appt_id)
    if not appointment:
        return jsonify({"msg": "Appointment not found"}), 404

    # update happens here:
    result = db.update_table("salon_appointment", "status", data.get("status"), "appointment_id", appt_id)

    if result == 0:
        cache.delete(f'/appointments/user/{user_id}/{appt_id}')
        cache.delete(f'/appointments/user/{user_id}')
        cache.delete(f'/appointments/')
    return jsonify({"msg": "Appointment updated successfully"}), 200

@api_bp.route('/appointments/<int:appt_id>', methods=['DELETE'])
@jwt_required()
def delete_appointment(appt_id):
    """
    Delete an appointment.
    """
    user_id = int(get_jwt_identity())
    user = User.get_by_id(user_id)
    if not user or user.user_type != "admin":
        return jsonify({"msg": "Admin access required"}), 403

    appointment = db.get_single_record("salon_appointment", "appointment_id", appt_id)
    if not appointment:
        return jsonify({"msg": "Appointment not found"}), 404

    # delete happens here:
    result = db.delete_from_table("salon_appointment", "appointment_id", appt_id)
    if result == 0:
        cache.delete(f'/appointments/user/{user_id}/{appt_id}')
        cache.delete(f'/appointments/user/{user_id}')
        cache.delete(f'/appointments/')
    return jsonify({"msg": "Appointment deleted successfully"}), 200

@api_bp.route('/docs')
def docs():
    return render_template('api_hs.html')
