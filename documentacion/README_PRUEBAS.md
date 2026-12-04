# NetAgent-IA · Validación del Proyecto 2

**3 de diciembre de 2026 · Costa Rica (UTC−06:00)**

**20 casos · 20 aprobados · 0 fallidos · 0 bloqueados.**

La validación se realizó en el proyecto GNS3 `Proyecto_AgenteIA_Redes`, con RouterOS 7.22.1. SSH autenticó a R1 y SW1 por `gns3tap0` con `scripts/ejecutar_con_vault.py`. CU-01 informó 9 interfaces de R1 y 10 de SW1.

## Resultados de integración

| Prueba | Estado | Evidencia |
|---|---|---|
| 03 · ICMP y SSH de gestión | Aprobada | E02 · E03 · T16 · T25 · T28 |
| 06 · CU-01 · interfaces de R1 y SW1 | Aprobada | E05 · T29 · T49 · J09 |
| 08 · CU-02 · bloquear PC1 con aprobación | Aprobada | E07 · T30 · T35 · J10 |
| 09 · CU-02 · PC1 pierde acceso y PC2 lo conserva | Aprobada | E09 · E10 · T34 · T36 |
| 10 · CU-02 · regla de firewall | Aprobada | E08 · T37 |
| 11 · CU-02 · idempotencia del bloqueo | Aprobada | E15 · T38 · J10 |
| 12 · CU-02 · desbloqueo y recuperación | Aprobada | E11 · E12 · T39 · T40 · T41 · J10 |
| 13 · CU-03 · comentario de ether2 | Aprobada | E13 · T43 · J11 |
| 14 · CU-03 · lectura independiente | Aprobada | E14 · T44 · T47 |
| 15 · CU-03 · idempotencia del comentario | Aprobada | E15 · T45 · J11 |
| 16 · Cancelación por rechazo humano | Aprobada | E16 · T46 · J11 |
| 20 · JSON, auditoría y function calling | Aprobada | E18 · T06 · J02 · J09 · J10 · J11 |

Después de corregir las banderas `RS`, Pytest aprobó **395 pruebas y 167 subpruebas** en la suite completa. La evidencia E01 y la salida T54 incluyen la prueba específica de puertos del puente con banderas combinadas.

## Archivos

- [Informe técnico en Word](Informe_Pruebas_Proyecto2.docx) y [PDF](Informe_Pruebas_Proyecto2.pdf).
- [Matriz de 20 casos](Matriz_Pruebas.xlsx) con la topología, las incidencias, la trazabilidad R1–R6 y el índice de evidencias.
- `evidencias/` contiene las capturas y salidas de terminal. Las filas E y T del índice indican su ubicación.
- `registros/registros_saneados/` contiene los JSON de auditoría identificados con J en la matriz. Se conservan localmente y también están en el ZIP de respaldo. Git excluye los registros. Las simulaciones están identificadas en el nombre y en el contenido.

## Pruebas locales

Desde la raíz del repositorio, ejecutar `.venv/bin/python -m pytest -q tests/`. La ruta `tests/` evita que Pytest recoja suites duplicadas de carpetas extraídas junto al código.

## Reproducción en GNS3

1. Encender el proyecto autorizado. Comprobar la ruta directa por `gns3tap0`, la identidad SSH de ambos CHR y que Ollama sirve el modelo local.
2. Configurar `ANSIBLE_VAULT_PASSWORD_FILE` durante la sesión con una ruta privada fuera del repositorio. Ejecutar desde la raíz:

   ```bash
   .venv/bin/python scripts/ejecutar_con_vault.py -- .venv/bin/python main.py
   ```

3. Para CU-01, pedir `Muéstrame el estado de las interfaces de R1 y SW1.`
4. Preparar Servidor-WAN según la sección siguiente. Para CU-02, pedir `Bloquea PC1 en R1 hacia el Servidor-WAN.`, revisar la vista previa y aprobar. Registrar los cuatro pings por VPCS y los contadores de la regla. Repetir la orden, luego pedir `Desbloquea PC1 en R1.`, aprobar y verificar la retirada, los pings y la repetición idempotente.
5. Para CU-03, guardar el comentario inicial y pedir `Cambia el comentario de ether2 en R1 a LAN-LAB.`. Aprobar tras revisar la vista previa. Confirmar por otra conexión SSH. Repetir el mismo comentario y rechazar con `n` una nueva propuesta. Restaurar el comentario previo y comprobar el estado desde otra lectura.

## Preparación de Servidor-WAN para CU-02

1. Abrir la consola del contenedor Alpine `Servidor-WAN`. Registrar la IPv4 de `eth0` y las rutas antes de cualquier cambio.

   ```bash
   ip -4 addr show dev eth0
   ip route show
   ```

2. Si `eth0` está activa y, como en la prueba, carece de la dirección requerida y de ruta predeterminada, añadir temporalmente la IPv4 y la puerta de enlace de referencia. Conservar toda configuración que ya exista.

   ```bash
   ip addr add 172.16.100.10/24 dev eth0
   ip route add default via 172.16.100.1 dev eth0
   ```

3. Ejecutar `ping 172.16.100.10 -c 4` desde PC1 y PC2. Ambas deben obtener 4/4 respuestas antes de aplicar el bloqueo.

4. Finalizado CU-02, retirar únicamente la ruta y la dirección que se añadieron en el paso 2. Repetir las lecturas del paso 1 y comparar con el estado inicial.

   ```bash
   ip route del default via 172.16.100.1 dev eth0
   ip addr del 172.16.100.10/24 dev eth0
   ```

   Evidencias T32, T33, T34 y T42.

## Cambios y trazabilidad

Los tres cambios respecto al Proyecto 1 figuran en el informe. La configuración predeterminada distingue dos controles: seis llamadas a herramientas por solicitud y doce pasos por sesión.

La hoja `Trazabilidad` vincula los requisitos R1–R6 del Proyecto 1 con los casos y las evidencias. La definición de R7 y R8 requiere el enunciado oficial del Proyecto 2, que no está disponible.

## Estado al cierre

Se confirmó por SSH que el comentario de R1/ether2 volvió a vacío, la regla temporal quedó ausente y coincidieron las direcciones IP, las rutas, el estado de ether2 y la exportación del firewall. La consola de Servidor-WAN confirmó el retiro de su IPv4 y ruta temporales. Evidencias T42 y T47.

E02 contiene la captura nativa de GNS3. La página de topología del informe muestra el lienzo. E02a documenta los nodos por API y E02b identifica sus puertos.

El ZIP contiene código, documentos y evidencias saneadas. Vault y los archivos privados de credenciales quedan fuera de la entrega.
