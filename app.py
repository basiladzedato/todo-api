from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todos.db"
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    done = db.Column(db.Boolean, default=False)
    def to_dict(self):
        return {"id": self.id, "title": self.title, "done": self.done}


@app.route("/")
def some_function():
    return "something"


@app.route("/todos")
def get_todos():
    todos = Todo.query.all()
    return jsonify([t.to_dict() for t in todos])

@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    new_todo = Todo(title=data["title"])
    db.session.add(new_todo)
    db.session.commit()
    return jsonify(new_todo.to_dict()), 201


@app.route("/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    todo = Todo.query.get_or_404(id)
    data = request.get_json()
    todo.title = data.get("title", todo.title)
    todo.done = data.get("done", todo.done)
    db.session.commit()
    return jsonify(todo.to_dict())

@app.route("/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):
    todo = Todo.query.get_or_404(id)
    db.session.delete(todo)
    db.session.commit()
    return jsonify({"message": "Deleted Successfully"})



if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)




