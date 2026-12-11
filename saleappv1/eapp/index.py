import math
<<<<<<< HEAD
from flask import render_template, request, redirect, flash
from eapp import app, dao, login
from flask_login import login_user, logout_user
=======

from flask import render_template, request

from eapp import app, dao
>>>>>>> ae29032ba0ce7042c11717173876dac6d21f0c88


@app.route('/')
def index():
<<<<<<< HEAD
    products = dao.load_products(kw=request.args.get('kw'),
                                 cate_id=request.args.get('category_id'),
=======
    products = dao.load_products(kw=request.args.get("kw"),
                                 cate_id=request.args.get("category_id"),
>>>>>>> ae29032ba0ce7042c11717173876dac6d21f0c88
                                 page=int(request.args.get('page', 1)))

    page_size = app.config['PAGE_SIZE']

    return render_template('index.html', products=products, pages=math.ceil(dao.count_products()/page_size))

<<<<<<< HEAD

=======
>>>>>>> ae29032ba0ce7042c11717173876dac6d21f0c88
@app.route('/login')
def login_view():
    return render_template('login.html')

<<<<<<< HEAD

@app.route('/login', methods=['post'])
def login_process():
    username = request.form.get('username')
    password = request.form.get('password')

    user = dao.authenticate(username, password)
    if user:
        login_user(user=user)
    else:
        flash('Thông tin đăng nhập không hợp lệ! Vui lòng kiểm tra lại', 'danger')

    next = request.args.get('next')
    if next:
        return redirect(next)

    return redirect('/admin')


@app.route('/logout')
def logout_process():
    logout_user()
    return redirect('/login')


=======
>>>>>>> ae29032ba0ce7042c11717173876dac6d21f0c88
@app.route('/register')
def register_view():
    return render_template('register.html')

<<<<<<< HEAD
@app.route('/register', methods=['post'])
def register_process():
    password = request.form.get('password')
    confirm = request.form.get('confirm')
    username = request.form.get('username')

    if not password or not confirm or password != confirm:
        flash('Mật khẩu không khớp!', 'danger')
    elif dao.check_existing_username(username) is not None:
        flash(f'{username} đã tồn tại!', 'danger')
    else:
        data = request.form.copy()
        del data['confirm']
        avatar = request.files.get('avatar')

        try:
            dao.add_user(**data, avatar=avatar)
        except Exception as ex:
            flash(f'Hệ thống bị lỗi, do {str(ex)}', 'danger')
        else:
            return redirect('/login')

    return redirect('/register')

@app.context_processor
def common_responses():
    return {
        'categories': dao.load_categories()
    }

@login.user_loader
def load_user(user_id):
    return dao.get_user_by_id(user_id)


if __name__ == '__main__':
    with app.app_context():
        from eapp import admin
=======
@app.context_processor
def common_response():

    return {
        'categories': dao.load_categories()
            }

if __name__ == "__main__":
    with app.app_context():
>>>>>>> ae29032ba0ce7042c11717173876dac6d21f0c88
        app.run(debug=True)
