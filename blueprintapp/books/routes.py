from flask import request,render_template,redirect,url_for,Blueprint

from blueprintapp.app import db
from blueprintapp.books.models import Books

books = Blueprint('books',__name__,template_folder='templates')


@books.route('/')
def index():
    books = Books.query.all()
    return render_template('books/index.html',books=books)


@books.route('/create',methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('books/create.html')
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')

        book = Books(title=title,author=author)

        db.session.add(book)
        db.session.commit()

        return redirect(url_for('books.index'))
    

    

