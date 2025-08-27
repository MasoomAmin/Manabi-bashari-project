from django.urls import path
from . import views

urlpatterns = [
    path("", views.DashboardView.as_view(), name="main-page"),
    path("employees",views.EmployeeListView.as_view(),name="employees"),
    path("employee-details/<int:id>",views.EmployeeDetailsView.as_view(),name="employee-details"),
    path("add-employee",views.AddEmployeeView.as_view(),name="add-employee"),
    path("edit/<model_name>/<int:pk>/<int:redirect_id>",views.EditView.as_view(),name="edit-item"),
    path("add-item/<model_name>/<int:pk>",views.AddView.as_view(),name="add-item"),
    path("add-address/<str:type>/<int:id>",views.AddAddressView.as_view(),name="add-address"),
    path("delete/<model_name>/<pk>/<int:redirect_id>",views.MyDeleteView.as_view(),name="delete-item"),
    path("generate-word/<int:id>",views.GenerateWordView.as_view(),name="gen-word"),
    path("export-excel/employees",views.ExportExcelEmployeeView.as_view(),name="export-excel-employees"),
    path("import-excel-employees",views.import_employees,name="import-excel-employees"),
    path("add-province",views.ProvinceView.as_view(),name="add-province"),
]
