# Importa tu clase del estándar
from app.shared.api_response import ApiResponse

# 1. Obtener todos los estudiantes
@router.get("", response_model=ApiResponse[list[Student]])
def find_all():
    data = students_service.find_all()
    return ApiResponse.success(data=data, message="Lista de estudiantes obtenida")

# 2. Buscar por ID
@router.get("/{student_id}", response_model=ApiResponse[Student])
def find_by_id(student_id: str):
    data = students_service.find_by_id(student_id)
    return ApiResponse.success(data=data, message="Estudiante encontrado")

# 3. Crear estudiante
@router.post("", status_code=201, response_model=ApiResponse[Student])
def create(body: CreateStudentDto):
    data = students_service.create(body)
    return ApiResponse.success(data=data, message="Estudiante creado exitosamente")

# 4. Actualizar estudiante
@router.patch("/{student_id}", response_model=ApiResponse[Student])
def update(student_id: str, body: UpdateStudentDto):
    data = students_service.update(student_id, body)
    return ApiResponse.success(data=data, message="Estudiante actualizado exitosamente")

# 5. Eliminar estudiante
@router.delete("/{student_id}", response_model=ApiResponse[Student])
def delete(student_id: str):
    deleted = students_service.delete(student_id)
    pets_service.delete_all_for_student(student_id)
    return ApiResponse.success(data=deleted, message="Estudiante eliminado exitosamente")