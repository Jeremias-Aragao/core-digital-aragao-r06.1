from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.auth_service import admin_required
from app.services.dashboard_service import admin_metrics
from app.services.module_service import list_all_modules
from app.models import Module
from app.extensions import db

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.route('/')
@admin_required
def dashboard():
    metrics = admin_metrics()
    modules = list_all_modules()
    return render_template('admin/dashboard.html', metrics=metrics, modules=modules)


@admin_bp.route('/modulos')
@admin_required
def modules():
    modules = list_all_modules()
    return render_template('admin/modules.html', modules=modules, editing_module=None)


@admin_bp.route('/modulos/novo', methods=['POST'])
@admin_required
def create_module():
    name = request.form.get('name', '').strip()
    slug = request.form.get('slug', '').strip().lower()
    category = request.form.get('category', '').strip()
    short_description = request.form.get('short_description', '').strip()
    full_description = request.form.get('full_description', '').strip()
    icon = request.form.get('icon', '').strip() or '🧩'
    route_base = request.form.get('route_base', '').strip()
    sort_order = int(request.form.get('sort_order', '0') or 0)
    is_public = request.form.get('is_public') == 'on'
    is_active = request.form.get('is_active') == 'on'
    is_installed = request.form.get('is_installed') == 'on'
    is_saas = request.form.get('is_saas') == 'on'
    show_on_home = request.form.get('show_on_home') == 'on'

    if not name or not slug or not category or not short_description or not route_base:
        flash('Preencha os campos obrigatórios do módulo.', 'danger')
        return redirect(url_for('admin.modules'))

    if Module.query.filter_by(slug=slug).first():
        flash('Já existe um módulo com esse slug.', 'danger')
        return redirect(url_for('admin.modules'))

    module = Module(
        name=name,
        slug=slug,
        category=category,
        short_description=short_description,
        full_description=full_description,
        icon=icon,
        route_base=route_base,
        sort_order=sort_order,
        is_public=is_public,
        is_active=is_active,
        is_installed=is_installed,
        is_saas=is_saas,
        show_on_home=show_on_home,
    )
    db.session.add(module)
    db.session.commit()
    flash('Módulo criado com sucesso.', 'success')
    return redirect(url_for('admin.modules'))


@admin_bp.route('/modulos/<int:module_id>/editar', methods=['GET', 'POST'])
@admin_required
def edit_module(module_id):
    module = Module.query.get_or_404(module_id)

    if request.method == 'POST':
        module.name = request.form.get('name', '').strip()
        module.slug = request.form.get('slug', '').strip().lower()
        module.category = request.form.get('category', '').strip()
        module.short_description = request.form.get('short_description', '').strip()
        module.full_description = request.form.get('full_description', '').strip()
        module.icon = request.form.get('icon', '').strip() or '🧩'
        module.route_base = request.form.get('route_base', '').strip()
        module.sort_order = int(request.form.get('sort_order', '0') or 0)
        module.is_public = request.form.get('is_public') == 'on'
        module.is_active = request.form.get('is_active') == 'on'
        module.is_installed = request.form.get('is_installed') == 'on'
        module.is_saas = request.form.get('is_saas') == 'on'
        module.show_on_home = request.form.get('show_on_home') == 'on'
        db.session.commit()
        flash('Módulo atualizado com sucesso.', 'success')
        return redirect(url_for('admin.modules'))

    modules = list_all_modules()
    return render_template('admin/modules.html', modules=modules, editing_module=module)


@admin_bp.route('/modulos/<int:module_id>/toggle', methods=['POST'])
@admin_required
def toggle_module(module_id):
    module = Module.query.get_or_404(module_id)
    module.is_active = not module.is_active
    db.session.commit()
    flash('Status do módulo atualizado.', 'info')
    return redirect(url_for('admin.modules'))


@admin_bp.route('/modulos/<int:module_id>/delete', methods=['POST'])
@admin_required
def delete_module(module_id):
    module = Module.query.get_or_404(module_id)
    db.session.delete(module)
    db.session.commit()
    flash('Módulo removido com sucesso.', 'info')
    return redirect(url_for('admin.modules'))
