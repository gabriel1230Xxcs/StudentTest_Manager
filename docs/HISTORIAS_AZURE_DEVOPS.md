# Historias de usuario — StudentTest Manager

Crear estas historias como elementos independientes en Azure DevOps o Jira. No basta con conservar este documento en GitHub.

## HU-01 — Inicio de sesión
**Como** administrador, **quiero** iniciar sesión con mis credenciales, **para** acceder de forma segura al sistema.

**Aceptación**
- Con usuario `admin` y contraseña válida, el sistema abre el panel.
- Se mantiene la sesión mientras el usuario navega.
- El usuario puede cerrar sesión.

**Rechazo**
- Credenciales incorrectas no permiten entrar.
- Un usuario no autenticado que visite `/dashboard` es redirigido al login.
- Campos requeridos vacíos no deben enviarse desde el formulario.

## HU-02 — Registrar estudiante
**Como** administrador, **quiero** registrar estudiantes con nombre, correo y edad, **para** mantener el padrón actualizado.

**Aceptación**
- Se registra un estudiante con datos válidos.
- La edad permitida está entre 16 y 100 años, inclusive.
- Se muestra confirmación y el registro aparece en el listado.

**Rechazo**
- Nombre vacío o de más de 80 caracteres.
- Correo inválido, de más de 120 caracteres o duplicado.
- Edad no numérica o fuera del rango 16–100.

## HU-03 — Consultar estudiantes
**Como** administrador, **quiero** consultar y buscar estudiantes, **para** localizar registros rápidamente.

**Aceptación**
- El listado muestra nombre, correo y edad.
- La búsqueda encuentra coincidencias por nombre o correo.
- Una búsqueda válida puede devolver uno o varios registros.

**Rechazo**
- Una búsqueda sin coincidencias no debe mostrar registros incorrectos.
- Un usuario no autenticado no puede acceder al listado.

## HU-04 — Actualizar estudiante
**Como** administrador, **quiero** modificar los datos de un estudiante, **para** corregir información registrada.

**Aceptación**
- Se pueden modificar nombre, correo y edad con datos válidos.
- El sistema confirma la actualización.
- La información nueva aparece en el listado.

**Rechazo**
- No se acepta nombre vacío o mayor de 80 caracteres.
- No se acepta correo inválido o duplicado en otro estudiante.
- No se acepta edad fuera del rango 16–100 ni un identificador inexistente.

## HU-05 — Eliminar estudiante
**Como** administrador, **quiero** eliminar un estudiante, **para** retirar registros que ya no correspondan.

**Aceptación**
- Al confirmar la eliminación, el registro deja de aparecer.
- Se muestra un mensaje de confirmación.
- La lista vacía presenta un mensaje informativo.

**Rechazo**
- Un usuario no autenticado no puede eliminar registros.
- Un identificador inexistente no debe eliminar otros registros.
- Si el usuario cancela la confirmación del navegador, el registro debe permanecer.
