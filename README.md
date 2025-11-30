# APIforCourseTrackingAtUniversities

Требования к API:



CRUD для всех моделей (University, Course, UniversityCourse)

Эндпоинт: /universities/{id}/courses/ — показать все курсы, преподаваемые в университете, с указанием семестра и длительности.

Фильтрация: по title курса и semester.

Сортировка: по длительности курса.

Поиск: по названию университета и курса.

Действие (@action): GET /universities/{id}/course-stats/ — вернуть общее количество курсов, читаемых в университете, и среднюю длительность. 
{
    "total_courses": 12,
    "average_duration": 8.3
}