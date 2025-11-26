from flask import Flask, request, jsonify

app = Flask(__name__)

# ---- Mock databases ----
EBK_DB = {"EBK12345": "Valid", "EBK77777": "Expired"}
NCA_DB = {"NCA-001": "Valid", "NCA-155": "Revoked"}
BORAQS_DB = {"BRQ/2025/88": "Valid"}
NEMA_DB = {"NEMA-2025-9921": "Valid"}

@app.post("/verify")
def verify():
    data = request.json
    reg_no = data.get("registration_number")
    body = data.get("body")

    if body == "EBK":
        status = EBK_DB.get(reg_no, "Not Found")
    elif body == "NCA":
        status = NCA_DB.get(reg_no, "Not Found")
    elif body == "BORAQS":
        status = BORAQS_DB.get(reg_no, "Not Found")
    elif body == "NEMA":
        status = NEMA_DB.get(reg_no, "Not Found")
    else:
        return jsonify({"error": "Invalid verification body"}), 400

    return jsonify({
        "registration_number": reg_no,
        "body": body,
        "status": status
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7000)
