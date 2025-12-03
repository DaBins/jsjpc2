from rest_framework import serializers
from .models import Favorite
from products.serializers import ProductSerializer

class FavoriteSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Favorite
        fields = ('id', 'product', 'product_id', 'created_at')

    def create(self, validated_data):
        user = self.context['request'].user
        product_id = validated_data['product_id']
        favorite, created = Favorite.objects.get_or_create(user=user, product_id=product_id)
        return favorite
