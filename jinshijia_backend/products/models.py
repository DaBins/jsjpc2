from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = (
        ('sofa', '沙发'),
        ('bed', '床'),
        ('chair', '椅榻'),
        ('table', '桌几'),
        ('cabinet', '柜架'),
        ('accessory', '小居品'),
    )

    name = models.CharField(max_length=200, verbose_name='商品名称')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name='分类')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='零售价')
    special_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='特价')
    brand = models.CharField(max_length=100, verbose_name='品牌', blank=True)
    material = models.CharField(max_length=100, verbose_name='材质', blank=True)
    grade = models.CharField(max_length=50, verbose_name='材质等级', blank=True)
    model = models.CharField(max_length=100, verbose_name='型号', blank=True)
    code = models.CharField(max_length=100, verbose_name='商品编号', blank=True)
    silver_code = models.CharField(max_length=100, verbose_name='银豹编码', blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '商品'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE, verbose_name='商品')
    image = models.ImageField(upload_to='products/', verbose_name='图片')
    sort = models.IntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '商品图片'
        verbose_name_plural = verbose_name
        ordering = ['sort']

    def __str__(self):
        return f"{self.product.name} - {self.sort}"
