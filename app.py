from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_DB'] = 'productdb'

mysql = MySQL(app)

 
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM products")
    data = cur.fetchall()
    return render_template('index.html', products=data)

# CREATE  
@app.route('/add', methods=['GET','POST'])
def add_product():
    if request.method == 'POST':
        pname = request.form.get('pname')
        price = request.form.get('price')
        qty = request.form.get('qty')

        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO products(pname,price,qty) VALUES(%s,%s,%s)",
            (pname, price, qty)
        )
        mysql.connection.commit()
        return redirect(url_for('index'))

    return render_template('add_product.html')

# UPDATE  
@app.route('/edit/<int:id>', methods=['GET','POST'])
def edit_product(id):
    cur = mysql.connection.cursor()

    if request.method == 'POST':
        pname = request.form.get('pname')
        price = request.form.get('price')
        qty = request.form.get('qty')

        cur.execute(
            "UPDATE products SET pname=%s,price=%s,qty=%s WHERE id=%s",
            (pname, price, qty, id)
        )
        mysql.connection.commit()
        return redirect(url_for('index'))

    cur.execute("SELECT * FROM products WHERE id=%s", (id,))
    product = cur.fetchone()
    return render_template('edit_product.html', product=product)

# DELETE  
@app.route('/delete/<int:id>')
def delete_product(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM products WHERE id=%s", (id,))
    mysql.connection.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)