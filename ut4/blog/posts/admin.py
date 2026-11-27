from django.contrib import admin

from .models import Post, PostLabelingDetail


class PostLabelingDetailInline(admin.TabularInline):
    model = PostLabelingDetail
    extra = 1


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('pid', 'title', 'slug', 'published', 'category', 'rating')
    search_fields = ('title', 'content')
    list_filter = ('published', 'category', 'rating')
    inlines = [PostLabelingDetailInline]
    # filter_horizontal = ('labels',)
    # prepopulated_fields = {'slug': ('title',)}


@admin.register(PostLabelingDetail)
class PostLabelingDetailAdmin(admin.ModelAdmin):
    pass
