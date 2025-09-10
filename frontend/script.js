const API_URL = 'http://127.0.0.1:8000';

document.addEventListener('DOMContentLoaded', () => {
    cargarTareas();
    
    document.getElementById('taskForm').addEventListener('submit', manejarEnvioFormulario);
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const filtro = e.target.getAttribute('data-filter');
            // Ahora el filtro será por 'Completada' o 'Pendiente'
            let estadoFiltro = null;
            if (filtro === 'completadas') {
                estadoFiltro = 'Completada';
            } else if (filtro === 'pendientes') {
                estadoFiltro = 'Pendiente';
            }
            cargarTareas(estadoFiltro);
        });
    });
    
    // Delegación de eventos para los botones dinámicos
    document.getElementById('tasksList').addEventListener('click', (e) => {
        if (e.target.classList.contains('toggle-btn')) {
            manejarCambioEstado(e);
        } else if (e.target.classList.contains('delete-btn')) {
            manejarEliminarTarea(e);
        }
    });
});

async function cargarTareas(estado = null) {
    try {
        let url = `${API_URL}/tareas`;
        if (estado) {
            url += `?estado=${estado}`;
        }
            
        const respuesta = await fetch(url);
        if (!respuesta.ok) {
            throw new Error(`Error ${respuesta.status}: ${respuesta.statusText}`);
        }
        const tareas = await respuesta.json();
        renderizarTareas(tareas);
    } catch (error) {
        console.error('Error cargando tareas:', error);
        alert('Error al cargar las tareas. Verifica que el servidor esté ejecutándose.');
    }
}

function renderizarTareas(tareas) {
    const listaTareas = document.getElementById('tasksList');
    listaTareas.innerHTML = '';
    
    tareas.forEach(tarea => {
        const estaCompletada = tarea.estado === 'Completada';
        const tarjetaTarea = document.createElement('div');
        tarjetaTarea.className = `col-md-4 mb-3`;
        tarjetaTarea.innerHTML = `
            <div class="card task-card ${estaCompletada ? 'completed' : ''}">
                <div class="card-body">
                    <h5 class="card-title">${tarea.titulo}</h5>
                    <p class="card-text">${tarea.descripcion || 'Sin descripción'}</p>
                    <div class="btn-group">
                        <button class="btn btn-sm ${estaCompletada ? 'btn-warning' : 'btn-success'} toggle-btn" 
                                data-id="${tarea.id}" data-estado="${tarea.estado}">
                            ${estaCompletada ? 'Marcar Pendiente' : 'Marcar Completada'}
                        </button>
                        <button class="btn btn-sm btn-danger delete-btn" data-id="${tarea.id}">Eliminar</button>
                    </div>
                </div>
            </div>
        `;
        listaTareas.appendChild(tarjetaTarea);
    });
}

async function manejarEnvioFormulario(e) {
    e.preventDefault();
    
    const titulo = document.getElementById('title').value;
    const descripcion = document.getElementById('description').value;
    
    if (!titulo.trim()) {
        alert('El título es obligatorio');
        return;
    }
    
    try {
        const respuesta = await fetch(`${API_URL}/tareas`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ titulo, descripcion })
        });
        
        if (respuesta.ok) {
            document.getElementById('taskForm').reset();
            cargarTareas();
        } else {
            const errorData = await respuesta.json();
            console.error('Error del servidor:', errorData);
            alert('Error al crear la tarea: ' + (errorData.detail || respuesta.statusText));
        }
    } catch (error) {
        console.error('Error creando tarea:', error);
        alert('Error al crear la tarea. Verifica la conexión con el servidor.');
    }
}

async function manejarCambioEstado(e) {
    const tareaId = e.target.getAttribute('data-id');
    const estadoActual = e.target.getAttribute('data-estado');
    const nuevoEstado = estadoActual === 'Completada' ? 'Pendiente' : 'Completada';
    
    try {
        const respuesta = await fetch(`${API_URL}/tareas/${tareaId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ estado: nuevoEstado })
        });
        
        if (respuesta.ok) {
            cargarTareas(); // Recargar la lista
        } else {
            const errorData = await respuesta.json();
            console.error('Error del servidor:', errorData);
            alert('Error al actualizar la tarea: ' + (errorData.detail || respuesta.statusText));
        }
    } catch (error) {
        console.error('Error actualizando tarea:', error);
        alert('Error al actualizar la tarea.');
    }
}

async function manejarEliminarTarea(e) {
    const tareaId = e.target.getAttribute('data-id');
    
    if (confirm('¿Estás seguro de que quieres eliminar esta tarea?')) {
        try {
            const respuesta = await fetch(`${API_URL}/tareas/${tareaId}`, {
                method: 'DELETE'
            });
            
            if (respuesta.ok) {
                cargarTareas();
            } else {
                const errorData = await respuesta.json();
                console.error('Error del servidor:', errorData);
                alert('Error al eliminar la tarea: ' + (errorData.detail || respuesta.statusText));
            }
        } catch (error) {
            console.error('Error eliminando tarea:', error);
            alert('Error al eliminar la tarea.');
        }
    }
}