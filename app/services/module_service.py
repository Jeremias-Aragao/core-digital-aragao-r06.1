from sqlalchemy import or_
from app.models import Module


def list_public_modules(limit=None):
    query = Module.query.filter_by(is_public=True, is_installed=True, is_active=True).order_by(Module.sort_order.asc(), Module.name.asc())
    if limit:
        query = query.limit(limit)
    return query.all()


def list_all_modules():
    return Module.query.order_by(Module.sort_order.asc(), Module.name.asc()).all()


def search_modules(search_term=''):
    query = Module.query
    if search_term:
        like = f'%{search_term}%'
        query = query.filter(or_(Module.name.ilike(like), Module.category.ilike(like), Module.short_description.ilike(like)))
    return query.order_by(Module.sort_order.asc(), Module.name.asc()).all()
