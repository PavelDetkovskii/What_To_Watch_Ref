# opinions_app/views.py

from flask import Blueprint, render_template, redirect, url_for, abort
from random import randrange
from .models import Opinion
from .forms import OpinionForm
from . import db

bp = Blueprint('main', __name__)

@bp.route('/')
def index_view():
    quantity = Opinion.query.count()
    if quantity == 0:
        # Если записей нет — просто покажем страницу с сообщением, а не 500
        return render_template('opinion.html', opinion=None)
    
    offset_value = randrange(quantity)
    opinion = Opinion.query.offset(offset_value).first()
    return render_template('opinion.html', opinion=opinion)

@bp.route('/add', methods=['GET', 'POST'])
def add_opinion_view():
    form = OpinionForm()
    if form.validate_on_submit():
        opinion = Opinion(
            title=form.title.data,
            text=form.text.data,
            source=form.source.data
        )
        db.session.add(opinion)
        db.session.commit()
        return redirect(url_for('main.opinion_view', id=opinion.id))
    return render_template('add_opinion.html', form=form)

@bp.route('/opinions/<int:id>')
def opinion_view(id):
    opinion = Opinion.query.get_or_404(id)
    return render_template('opinion.html', opinion=opinion)