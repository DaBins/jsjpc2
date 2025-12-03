from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET"])
def index(request):
    """API 首页欢迎信息"""
    return JsonResponse({
        'message': '欢迎访问今世家进口家居网 API',
        'version': '1.0',
        'endpoints': {
            'admin': '/admin/',
            'user': {
                'register': '/api/user/register',
                'login': '/api/user/login',
                'profile': '/api/user/profile',
            },
            'product': {
                'list': '/api/product/list',
                'detail': '/api/product/<id>',
            },
            'favorite': {
                'add': '/api/favorite/add',
                'remove': '/api/favorite/remove',
                'list': '/api/favorite/list',
            }
        },
        'docs': {
            'admin_login': {
                'username': '13800000000',
                'password': 'admin',
                'url': '/admin/'
            }
        }
    }, json_dumps_params={'ensure_ascii': False, 'indent': 2})
