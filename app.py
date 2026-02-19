from flask import Flask, render_template

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('home.html')

# Students List Page
@app.route('/students')
def students():
    student_list = ["Alice", "Bob", "Charlie"]
    return render_template('students.html', students=student_list)

# Result Page
@app.route('/result/<int:marks>')
def result(marks):
    return render_template('result.html', marks=marks)

if __name__ == '__main__':
    app.run(debug=True)
