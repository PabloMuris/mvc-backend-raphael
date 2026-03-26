from rest_framework import permissions

class IsAlunoReadOnly(permissions.BasePermission):
    """
    Permite acesso de leitura para usuários do grupo 'aluno'.
    Outros usuários (como bibliotecários ou admins) têm acesso total.
    """
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
            
        is_aluno = request.user.groups.filter(name='aluno').exists()
        
        if is_aluno:
            return request.method in permissions.SAFE_METHODS
            
        return True 

    def has_object_permission(self, request, view, obj):
        is_aluno = request.user.groups.filter(name='aluno').exists()
        if not is_aluno:
            return True
            
        if request.method in permissions.SAFE_METHODS:

            if hasattr(obj, 'user'): 
                return obj.user == request.user
            return True
            
        return False