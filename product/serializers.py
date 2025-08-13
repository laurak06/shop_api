from rest_framework.serializers import ModelSerializer

from account.serializers import UserSerializer
from review.serializers import CommentSerializer

from .models import Product


class ProductSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['likes'] = instance.likes.all().count()
        repr['comments'] = CommentSerializer(instance.comments.all(), many=True).data
        return repr

    # здесь мы передаем юзера в customer, при помощи context, внутри context хранится request, он там появился благодаря функции get_serializer_context в файле views.py
    # def to_representation(self, instance):
    #     repr = super().to_representation(instance)
    #     repr['customer'] = UserSerializer(self.context.get('request').user)
    #     return repr 

    def create(self, validated_data):
        validated_data['customer'] = self.context.get('request').user
        product = super().create(validated_data)
        return product
    
