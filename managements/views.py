from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

class DashBoardView(LoginRequiredMixin, TemplateView):
    template_name = 'managements/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        print(f"DEBUG: {user.username} istifadəçisinin qrupları: {user.groups.all()}")

        context['is_manager'] = user.groups.filter(name__iexact='Manager').exists()
        context['is_employee'] = user.groups.filter(name__iexact='Employee').exists()
        
        return context
class ManagerOnlyView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = "managements/manager_panel.html"

    def test_func(self):
        # Admin (superuser) hər zaman baxa bilsin deyə or yoxlaması əlavə etdim
        return self.request.user.is_superuser or self.request.user.groups.filter(name="Manager").exists()

class EmployeeOnlyView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = "managements/employee_panel.html"

    def test_func(self):
        return self.request.user.is_superuser or self.request.user.groups.filter(name="Employee").exists()