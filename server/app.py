from server.config import app

# Import routes so Flask registers them
from resources import auth
from resources import posts


@app.route("/")
def home():
    return {
        "message": "Productivity app is running"
    }


if __name__ == "__main__":
    app.run(debug=True)
    
