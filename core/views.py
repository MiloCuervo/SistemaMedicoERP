from django.shortcuts import render
from django.contrib.auth.decorators import login_required   
from users.models import UserRole

@login_required
def dashboard_view(request):
    
    # Get all roles associated with the user
    user_roles = UserRole.objects.filter(user=request.user)

    # Define a dictionary to hold the highest permission level for each module
    permissions = {
        'customers' : 0,
        'suppliers' : 0,
        'materials' : 0,
        'purchases' : 0,
        'sales' : 0,
        'inventory' : 0,
        'accounting' : 0,
        'reporting' : 0,
    }

    # Iterate through each role and update the permissions dictionary with the highest permission level for each module
    for user_role in user_roles:
        role = user_role.role
        for module in permissions.keys():
            current_permission = getattr(role,module)
            if current_permission > permissions[module]:
                permissions[module] = current_permission

    # Prepare the context for rendering the dashboard template
    context = {
        'user': request.user,
        'permissions': permissions,
        'roles': [ur.role.role_name for ur in user_roles],
    }

    return render(request, 'core/dashboard.html', context) # Render the dashboard template with the context containing user information and permissions