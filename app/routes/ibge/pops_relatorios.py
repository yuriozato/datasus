from . import ibge_bp
from flask import render_template, request, redirect, url_for, flash, send_file
from app.utilitarios.wraps import with_db
from app.services.ibge.buscas.db_pops import db_pops_filtros
from app.services.ibge.buscas.db_validators import db_buscar_uf_codigo
from app.utilitarios.parse_utils import parse_int, parse_ano
from app.utilitarios.validators import validar, validar_campo_obrigatorio, validar_sexo

@ibge_bp.route('/buscas', methods=['GET', 'POST'])
@with_db
def pops_buscas(conn):
    filtros = {}

    def erro_validacao(mensagem):
        flash(mensagem, 'error')
        return render_template('ibge/buscas.html')

    if request.method == 'POST':
        filtros['ano'] = request.form.get('ano', '').strip()
        erro = validar(filtros['ano'], validar_campo_obrigatorio, parse_ano)
        if erro:
            return erro_validacao(erro)
        
        filtros['uf_codigo'] = request.form.get('uf_codigo', '').strip()
        erro = validar(filtros['uf_codigo'], validar_campo_obrigatorio, parse_int)
        if erro:
            return erro_validacao(erro)
        if not db_buscar_uf_codigo(conn, filtros['uf_codigo']):
            return erro_validacao('UF não existe.')

        filtros['sexo'] = request.form.get('sexo').strip()
        if filtros['sexo'] == '':
            filtros['sexo'] is None
        else:
            erro = validar_sexo(filtros['sexo'])
            if erro:
                return erro_validacao(erro)

        filtros['idade_inicial'] = request.form.get('idade_inicial').strip() or None
        if filtros['idade_inicial']:
            filtros['idade_inicial'] = filtros['idade_inicial'].zfill(3)

        filtros['idade_final'] = request.form.get('idade_final').strip() or None
        if filtros['idade_final']:
            filtros['idade_final'] = filtros['idade_final'].zfill(3)

        try:
            output = db_pops_filtros(conn, filtros)
            if output:
                return send_file(
                    output,
                    as_attachment=True,
                    download_name=f"registros.xlsx",
                    mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            
            else:
                flash("erro ao gerar arquivo", 'danger')
                return redirect(url_for('ibge.pops_buscas'))
        
        except Exception as e:
            flash(f"Erro: {e}")

    return render_template('ibge/buscas.html', filtros=filtros)