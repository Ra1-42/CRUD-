from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="testcrud"
    )


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/search_student', methods=['GET'])
def search_student():
    prn = request.args.get('prn')
    if not prn:
        return jsonify({"error": "PRN is required"}), 400

    try:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        query = "SELECT * FROM studentrecord WHERE prn = %s"
        cursor.execute(query, (prn,))
        result = cursor.fetchone()
        if result:
            return jsonify({
                "found": True,
                "name": result['name'],
                "email": result['email'],
                "mobile_number": result['mobile_number']
            })
        else:
            return jsonify({"found": False})
    except mysql.connector.Error as err:
        return jsonify({"error": str(err)})
    finally:
        cursor.close()
        db.close()


@app.route('/save_student', methods=['POST'])
def save_student():
    data = request.get_json()
    prn = data.get("prn")
    name = data.get("name")
    email = data.get("email")
    mobile_number = data.get("mobile_number")

    if not prn or not name or not email or not mobile_number:
        return jsonify({"error": "All fields are required"}), 400

    try:
        db = get_db_connection()
        cursor = db.cursor()
        query = "INSERT INTO studentrecord (prn, name, email, mobile_number) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (prn, name, email, mobile_number))
        db.commit()
        return jsonify({"message": "Student data saved successfully"})
    except mysql.connector.Error as err:
        return jsonify({"error": str(err)})
    finally:
        cursor.close()
        db.close()


if __name__ == '__main__':
    app.run(debug=True)
