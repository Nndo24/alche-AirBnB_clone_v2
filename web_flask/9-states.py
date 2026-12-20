#!/usr/bin/python3
"""Starts a Flask web application."""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)


@app.teardown_appcontext
def close_db(error):
    """Remove the current SQLAlchemy Session."""
    storage.close()


@app.route("/states", strict_slashes=False)
@app.route("/states/<id>", strict_slashes=False)
def states(id=None):
    """Display HTML page with list of states or one state."""
    all_states = storage.all(State).values()
    if id is None:
        states = sorted(all_states, key=lambda x: x.name)
        return render_template("9-states.html",
                               states=states, id=None)
    state = None
    for s in all_states:
        if s.id == id:
            state = s
            break
    return render_template("9-states.html",
                           state=state, id=id)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
