from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from .forms import StudentForm, OTMForm, GroupForm
from .models import *

class HomeStudents(ListView):
    model = Students
    template_name = 'home_students.html'
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Main'
        context['groups'] = Groups.objects.all()
        return context
    
    def get_queryset(self):
        return Students.objects.all()
    
class StudentsByGroup(ListView):
    model = Students
    template_name = 'groups.html'
    context_object_name = 'student'
    allow_empty = False

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['group'] = Groups.objects.all()
        return context
    
    def get_queryset(self):
        group = get_object_or_404(Groups, pk=self.kwargs['pk'])
        return Students.objects.filter(group_id=group)
    
class EnterUniversity(TemplateView):
    template_name = 'university_groups.html'

    def get(self, request, pk, *args, **kwargs):
        otm = get_object_or_404(OTMs, pk=pk)
        groups = otm.groups.all() 
        context = {
            'otm': otm,
            'groups': groups
        }
        return render(request, self.template_name, context)

class EnterGroup(TemplateView):
    template_name = 'group_students.html'

    def get(self, request, pk, *args, **kwargs):
        group = get_object_or_404(Groups, pk=pk)
        students = group.student.all()
        context = {
            'group': group,
            'students': students
        }
        return render(request, self.template_name, context)
    
class HomeStudents(ListView):
    model = OTMs
    template_name = 'home_students.html'
    context_object_name = 'otms'
    
# =====================================
class ViewStudent(DetailView):
    model = Students
    context_object_name = 'student'
    template_name = 'student_detail.html'
    pk_url_kwarg = 'pk'


class CreateStudent(CreateView):
    form_class = StudentForm
    template_name = 'add_student.html'
    success_url = reverse_lazy('home')

class UpdateStudent(UpdateView):
    model = Students
    form_class = StudentForm 
    template_name = 'update_student.html'
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'pk'

class DeleteStudent(DeleteView):
    model = Students
    template_name = 'students_confirm_delete.html'
    success_url = reverse_lazy('home')

# =====================================
class ViewOTM(DetailView):
    model = OTMs
    context_object_name = 'otm'
    template_name = 'otm_detail.html'
    pk_url_kwarg = 'pk'

class CreateOTM(CreateView):
    form_class = OTMForm
    template_name = 'add_otm.html'
    success_url = reverse_lazy('home')

class UpdateOTM(UpdateView):
    model = OTMs
    form_class = OTMForm
    template_name = 'update_otm.html'
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'pk'

class DeleteOTM(DeleteView):
    model = OTMs
    template_name = 'otms_confirm_delete.html'
    success_url = reverse_lazy('home')
# =====================================


class ViewGroup(DetailView):
    model = Groups
    context_object_name = 'group'
    template_name = 'group_detail.html'
    pk_url_kwarg = 'pk'

class CreateGroup(CreateView):
    form_class = GroupForm
    template_name = 'add_group.html'
    success_url = reverse_lazy('home')

class UpdateGroup(UpdateView):
    model = Groups
    form_class = GroupForm
    template_name = 'update_group.html'
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'pk'

class DeleteGroup(DeleteView):
    model = Groups
    template_name = 'groups_confirm_delete.html'
    success_url = reverse_lazy('home')

