from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from basic.models import Post
from .forms import PostForm


class PostListView(ListView):
    model = Post
    template_name = 'Restprac/base.html'
    context_object_name = 'posts'
    ordering = []
    paginate_by = 5

class PostDetailView(DetailView):
    model = Post
    template_name = 'Restprac/post_detail.html'
    
    
class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'Restprac/post_form.html'
    success_url = reverse_lazy('post-list')
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    