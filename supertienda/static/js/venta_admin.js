document.addEventListener('DOMContentLoaded', function () {
    // 1. Crea el cuadro visual del Total General debajo de la tabla de detalles
    const contenedorInline = document.querySelector('.inline-group');
    let spanTotalGeneral = null;

    if (contenedorInline) {
        const cajaTotal = document.createElement('div');
        cajaTotal.style.cssText = 'text-align: right; padding: 14px 20px; background: #f8f9fa; border: 1px solid #dee2e6; border-radius: 4px; margin-top: 10px; font-size: 16px; font-weight: bold; color: #333;';
        cajaTotal.innerHTML = 'TOTAL VENTA: <span id="total-general-venta" style="color: #198754; font-size: 20px; margin-left: 8px;">Q 0.00</span>';
        contenedorInline.appendChild(cajaTotal);
        spanTotalGeneral = document.getElementById('total-general-venta');
    }

    // 2. Suma todas las filas visibles (ignorando las marcadas para eliminar o filas vacías plantilla)
    function actualizarTotalGeneral() {
        if (!spanTotalGeneral) return;
        let totalGeneral = 0;

        const filas = document.querySelectorAll('.inline-group tbody tr.form-row:not(.empty-form)');
        filas.forEach(fila => {
            const checkEliminar = fila.querySelector('input[type="checkbox"][name$="-DELETE"]');
            // Si la fila fue marcada para eliminar, no se suma
            if (checkEliminar && checkEliminar.checked) return;

            const inputCantidad = fila.querySelector('input[name$="-cantidad"]');
            const inputPrecio = fila.querySelector('input[name$="-precio_actual"]');

            if (inputCantidad && inputPrecio) {
                const cantidad = parseFloat(inputCantidad.value) || 0;
                const precio = parseFloat(inputPrecio.value) || 0;
                totalGeneral += cantidad * precio;
            }
        });

        spanTotalGeneral.textContent = 'Q ' + totalGeneral.toLocaleString('en-US', {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        });
    }

    // 3. Calcula el subtotal de una fila individual y luego actualiza el Total General
    function actualizarSubtotal(fila) {
        if (!fila) return;

        const inputCantidad = fila.querySelector('input[name$="-cantidad"]');
        const inputPrecio = fila.querySelector('input[name$="-precio_actual"]');
        const celdaSubtotal = fila.querySelector('.field-ver_subtotal p');

        if (inputCantidad && inputPrecio && celdaSubtotal) {
            const cantidad = parseFloat(inputCantidad.value) || 0;
            const precio = parseFloat(inputPrecio.value) || 0;
            const subtotal = cantidad * precio;

            celdaSubtotal.textContent = 'Q ' + subtotal.toLocaleString('en-US', {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            });
        }

        actualizarTotalGeneral();
    }

    // Evento al cambiar el producto seleccionado
    document.addEventListener('change', function (e) {
        if (e.target && e.target.name && e.target.name.endsWith('-producto')) {
            const selectProducto = e.target;
            const productoId = selectProducto.value;
            const fila = selectProducto.closest('tr');
            const inputPrecio = fila.querySelector('input[name$="-precio_actual"]');

            if (productoId && inputPrecio) {
                fetch(`/api/precio-producto/${productoId}/`)
                    .then(response => response.json())
                    .then(data => {
                        inputPrecio.value = data.precio.toFixed(2);
                        actualizarSubtotal(fila);
                    })
                    .catch(error => console.error('Error al obtener el precio:', error));
            } else if (inputPrecio) {
                inputPrecio.value = '';
                actualizarSubtotal(fila);
            }
        }

        // Recalcula si marcan o desmarcan la casilla de eliminar en una venta ya guardada
        if (e.target && e.target.name && e.target.name.endsWith('-DELETE')) {
            actualizarTotalGeneral();
        }
    });

    // Evento al escribir cantidad o precio
    document.addEventListener('input', function (e) {
        if (e.target && e.target.matches('input[name$="-cantidad"], input[name$="-precio_actual"]')) {
            const fila = e.target.closest('tr');
            actualizarSubtotal(fila);
        }
    });

    // Evento al hacer clic en el botón de eliminar fila nueva (la "X")
    document.addEventListener('click', function (e) {
        if (e.target && e.target.closest('.inline-deletelink')) {
            setTimeout(actualizarTotalGeneral, 50);
        }
    });

    // Calcula el total inicial al cargar la página (útil si estás editando una venta existente)
    actualizarTotalGeneral();
});
