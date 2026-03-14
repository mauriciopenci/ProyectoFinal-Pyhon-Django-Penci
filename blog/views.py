from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Post
from django.views.generic import TemplateView

class PostList(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"

class PostDetail(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen']
    template_name = "blog/post_form.html"
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        """Asigna automáticamente el usuario logueado como autor del post"""
        form.instance.autor = self.request.user
        return super().form_valid(form)

class PostUpdate(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'contenido', 'imagen']
    template_name = "blog/post_form.html"
    success_url = reverse_lazy('post_list')

    def test_func(self):
        """Restringe el acceso: solo el autor puede editar su publicación"""
        post = self.get_object()
        return self.request.user == post.autor

class PostDelete(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy('post_list')

    def test_func(self):
        """Restringe el borrado: solo el autor tiene permisos de eliminación"""
        post = self.get_object()
        return self.request.user == post.autor

class AboutView(TemplateView):
    template_name = "blog/about.html"