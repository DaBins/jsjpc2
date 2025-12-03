from django.core.management.base import BaseCommand
from products.models import Product

class Command(BaseCommand):
    help = '创建示例商品数据'

    def handle(self, *args, **options):
        # 创建示例商品
        products_data = [
            {
                'name': '北欧简约布艺沙发',
                'category': 'sofa',
                'price': 5999.00,
                'special_price': 4999.00,
                'brand': '宜家',
                'material': '布艺',
                'grade': 'A级',
                'model': 'SF-001',
                'code': 'P001',
                'silver_code': 'YB001',
            },
            {
                'name': '现代简约实木床',
                'category': 'bed',
                'price': 8999.00,
                'special_price': None,
                'brand': '林氏木业',
                'material': '橡木',
                'grade': 'AAA级',
                'model': 'BD-002',
                'code': 'P002',
                'silver_code': 'YB002',
            },
            {
                'name': '人体工学办公椅',
                'category': 'chair',
                'price': 2999.00,
                'special_price': 2499.00,
                'brand': 'Herman Miller',
                'material': '网布+金属',
                'grade': 'S级',
                'model': 'CH-003',
                'code': 'P003',
                'silver_code': 'YB003',
            },
            {
                'name': '实木餐桌',
                'category': 'table',
                'price': 4599.00,
                'special_price': None,
                'brand': '源氏木语',
                'material': '胡桃木',
                'grade': 'AA级',
                'model': 'TB-004',
                'code': 'P004',
                'silver_code': 'YB004',
            },
            {
                'name': '北欧风格书柜',
                'category': 'cabinet',
                'price': 3299.00,
                'special_price': 2799.00,
                'brand': '曲美',
                'material': '实木颗粒板',
                'grade': 'A级',
                'model': 'CB-005',
                'code': 'P005',
                'silver_code': 'YB005',
            },
            {
                'name': '创意陶瓷花瓶',
                'category': 'accessory',
                'price': 299.00,
                'special_price': 199.00,
                'brand': '无印良品',
                'material': '陶瓷',
                'grade': 'A级',
                'model': 'AC-006',
                'code': 'P006',
                'silver_code': 'YB006',
            },
        ]

        for data in products_data:
            product, created = Product.objects.get_or_create(
                code=data['code'],
                defaults=data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'成功创建商品: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'商品已存在: {product.name}'))

        self.stdout.write(self.style.SUCCESS(f'\n总共创建了 {Product.objects.count()} 个商品'))
