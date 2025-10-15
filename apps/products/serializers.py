from rest_framework import serializers
from apps.products.id_generator import generate_id
from apps.products.models import Product, Category, Brand
from django.utils.text import slugify


class ProductModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        extra_kwargs = {
            'created_at': {'read_only': True},
            'updated_at': {'read_only': True},
            'slug': {'read_only': True},
            'is_active': {'read_only': True},
        }


    def create(self, validated_data):
        slug_base = slugify(validated_data.get('name'))
        slug = slug_base

        while Product.objects.filter(slug=slug).exists():
            slug = f"{slug_base}-{generate_id()}"
        validated_data['slug'] = slug
        return Product.objects.create(**validated_data)


    @staticmethod
    def validate_name(value):
        if value is None:
            raise serializers.ValidationError("Name must contain more than 1 characters")
        return value


    @staticmethod
    def validate_price(value):
        if value < 0:
            raise serializers.ValidationError("Price should be greater than 0")
        return value


    @staticmethod
    def validate_stock_quantity(value):
        if not value >= 0:
            raise serializers.ValidationError("Quantity should be positive!")
        return value



    @staticmethod
    def validate_discount_percentage(value):
       if not 0 < value <= 100:
           raise serializers.ValidationError("Discount percentage should be between 0-100")
       return value


    @staticmethod
    def validate_category(value):
        category = Category.objects.filter(id=value.id).exists()
        if not category:
            raise serializers.ValidationError("No such category exists")
        return value


    @staticmethod
    def validate_brand(value):
        category = Brand.objects.filter(id=value.id).exists()
        if not category:
            raise serializers.ValidationError("No such brand exists")
        return value


class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'




