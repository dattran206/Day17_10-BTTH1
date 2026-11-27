
import math
from flask import render_template, request, redirect
from unicodedata import category

from eapp import app, dao


@app.route('/')
def index():
    products = dao.load_products(kw=request.args.get('kw'),
                                 cate_id=request.args.get('category_id'),
                                 page=int(request.args.get('page', 1)))
    page_size= app.config['PAGE_SIZE']

    return render_template('index.html', products=products, pages=math.ceil(dao.count_product()/page_size))


@app.route('/login')
def login_view():
    return render_template('login.html')

@app.route('/login', methods=['post'])
def login_process():
    username = request.form.get('username')
    password = request.form.get('password')


    u = dao.authenticate(username, password)

    return redirect('/')

@app.route('/register')
def register_view():
    return render_template('register.html')

@app.context_processor
def common_responses():


    return {
        'categories': dao.load_categories()
    }


if __name__ == '__main__':
    with app.app_context():
        from eapp import admin
        app.run(debug=True)
