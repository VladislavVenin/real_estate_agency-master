from django.contrib import admin

from .models import Flat, Complaint, Owner


class OwnerInline(admin.TabularInline):
    model = Owner.flats.through
    raw_id_fields = ['owner']
    extra = 1


@admin.register(Flat)
class FlatAdmin(admin.ModelAdmin):
    list_display = ['address', 'price', 'new_building', 'construction_year', 'town', 'owners_phonenumber', 'pure_owners_phonenumber']
    list_editable = ['new_building']
    search_fields = ['town']
    readonly_fields = ['created_at']
    list_filter = ['new_building', 'rooms_number', 'has_balcony']
    raw_id_fields = ['liked_by']
    inlines = [OwnerInline]
    exclude = ['flats']

    def owners_phonenumber(self, obj):
        owner = obj.owners.all()[0]
        return owner.phonenumber
    owners_phonenumber.short_description = 'Номер владельца'

    def pure_owners_phonenumber(self, obj):
        owner = obj.owners.all()[0]
        return owner.pure_phonenumber
    pure_owners_phonenumber.short_description = 'Нормализованный номер владельца'


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ['complainter', 'complaint_to']
    raw_id_fields = ['complainter', 'complaint_to']


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ['name', 'phonenumber']
    raw_id_fields = ['flats']
