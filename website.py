from flask import Flask
from flask import url_for, redirect
from flask import render_template, request
import database_films as db

app = Flask(__name__)

@app.route('/series',methods=["GET","POST"])
def series():
    if request.method == "GET":
        return render_template("index.html")

@app.route('/rated_series', methods=['GET'])
def rated_series():
    if request.method == 'GET':
        with db.Session() as sess:
            rated_series_list = sess.query(db.Series).all()
            print("DEBUG:", rated_series_list)
        return render_template('rated_series.html',data=rated_series_list)


if __name__ == '__main__':
    app.run(debug=True, port = 8000)