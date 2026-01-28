from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5008)

# type (superuser) with the following credentials: nasr, with passwd: 123
# type with the following credentials: user: appoint_manager1, passwd: 456 
# type with the following credentials: user: user_manager1, passwd: 123

#professional  (active) password: professional
#professional1 (inactive) password: professional1
#client password: client
