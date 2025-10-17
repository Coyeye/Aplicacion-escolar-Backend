from django.db.models import *
from django.db import transaction
from web_movil_escolar_api.serializers import UserSerializer
from web_movil_escolar_api.serializers import *
from web_movil_escolar_api.models import *
from rest_framework import permissions
from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.models import Group, User

# ===============================================
# 🔹 Vista para listar perfil del usuario logueado
# ===============================================
class AdminAll(generics.CreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, *args, **kwargs):
        user = request.user
        # Puedes agregar lógica para devolver el perfil según el rol
        return Response({"message": f"Bienvenido, {user.username}"})


# ===============================================
# 🔹 Registro de Administrador
# ===============================================
class AdminView(generics.CreateAPIView):
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        user = UserSerializer(data=request.data)

        if user.is_valid():
            rol = request.data['rol']
            first_name = request.data['first_name']
            last_name = request.data['last_name']
            email = request.data['email']
            password = request.data['password']

            existing_user = User.objects.filter(email=email).first()
            if existing_user:
                return Response({"message": f"El usuario {email} ya existe."}, status=400)

            user = User.objects.create(
                username=email,
                email=email,
                first_name=first_name,
                last_name=last_name,
                is_active=True
            )
            user.set_password(password)
            user.save()

            group, created = Group.objects.get_or_create(name=rol)
            group.user_set.add(user)

            admin = Administradores.objects.create(
                user=user,
                clave_admin=request.data.get("clave_admin", ""),
                telefono=request.data.get("telefono", ""),
                rfc=request.data.get("rfc", "").upper(),
                edad=request.data.get("edad", None),
                ocupacion=request.data.get("ocupacion", "")
            )
            admin.save()

            return Response({"admin_created_id": admin.id}, status=201)

        return Response(user.errors, status=status.HTTP_400_BAD_REQUEST)


# ===============================================
# 🔹 Registro de Alumno
# ===============================================
class AlumnoView(generics.CreateAPIView):
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        user = UserSerializer(data=request.data)

        if user.is_valid():
            rol = request.data['rol']
            first_name = request.data['first_name']
            last_name = request.data['last_name']
            email = request.data['email']
            password = request.data['password']

            existing_user = User.objects.filter(email=email).first()
            if existing_user:
                return Response({"message": f"El usuario {email} ya existe."}, status=400)

            user = User.objects.create(
                username=email,
                email=email,
                first_name=first_name,
                last_name=last_name,
                is_active=True
            )
            user.set_password(password)
            user.save()

            group, created = Group.objects.get_or_create(name=rol)
            group.user_set.add(user)

            alumno = Alumnos.objects.create(
                user=user,
                matricula=request.data.get("matricula", ""),
                fecha_nacimiento=request.data.get("fecha_nacimiento", None),
                curp=request.data.get("curp", "").upper(),
                rfc=request.data.get("rfc", "").upper(),
                edad=request.data.get("edad", None),
                telefono=request.data.get("telefono", ""),
                ocupacion=request.data.get("ocupacion", "")
            )
            alumno.save()

            return Response({"alumno_created_id": alumno.id}, status=201)

        return Response(user.errors, status=status.HTTP_400_BAD_REQUEST)


# ===============================================
# 🔹 Registro de Maestro
# ===============================================
class MaestroView(generics.CreateAPIView):
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        user = UserSerializer(data=request.data)

        if user.is_valid():
            rol = request.data['rol']
            first_name = request.data['first_name']
            last_name = request.data['last_name']
            email = request.data['email']
            password = request.data['password']

            existing_user = User.objects.filter(email=email).first()
            if existing_user:
                return Response({"message": f"El usuario {email} ya existe."}, status=400)

            user = User.objects.create(
                username=email,
                email=email,
                first_name=first_name,
                last_name=last_name,
                is_active=True
            )
            user.set_password(password)
            user.save()

            group, created = Group.objects.get_or_create(name=rol)
            group.user_set.add(user)

            maestro = Maestros.objects.create(
                user=user,
                id_trabajador=request.data.get("id_trabajador", ""),
                fecha_nacimiento=request.data.get("fecha_nacimiento", None),
                telefono=request.data.get("telefono", ""),
                rfc=request.data.get("rfc", "").upper(),
                cubiculo=request.data.get("cubiculo", ""),
                area_investigacion=request.data.get("area_investigacion", ""),
                materias_json=request.data.get("materias_json", [])
            )
            maestro.save()

            return Response({"maestro_created_id": maestro.id}, status=201)

        return Response(user.errors, status=status.HTTP_400_BAD_REQUEST)
