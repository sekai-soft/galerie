from flask import request, Blueprint
from flask_babel import _
from galerie_flask.utils import DEFAULT_MAX_DEAD_FEED_REASON_CHECK
from galerie_flask.actions_blueprint import make_toast, cookie_max_age


set_max_dead_feed_reason_check_bp = Blueprint('set_max_dead_feed_reason_check', __name__)


@set_max_dead_feed_reason_check_bp.route('/set_max_dead_feed_reason_check', methods=['POST'])
def set_max_dead_feed_reason_check():
    max_dead_feed_reason_check = request.form.get('max_dead_feed_reason_check', DEFAULT_MAX_DEAD_FEED_REASON_CHECK)

    resp = make_toast(200, _("Setting updated"))
    resp.set_cookie('max_dead_feed_reason_check', max_dead_feed_reason_check, max_age=cookie_max_age)
    return resp
