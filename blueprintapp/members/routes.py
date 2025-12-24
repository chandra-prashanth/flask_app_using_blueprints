from flask import request,render_template,redirect,url_for,Blueprint

from blueprintapp.app import db
from blueprintapp.members.models import Member

members = Blueprint('members',__name__,template_folder='templates')


@members.route('/')
def index():
    members = Member.query.all()
    return render_template('members/index.html',members=members)


@members.route('/create',methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('members/create.html')
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        member = Member(name=name,email=email)

        db.session.add(member)
        db.session.commit()

        return redirect(url_for('members.index'))