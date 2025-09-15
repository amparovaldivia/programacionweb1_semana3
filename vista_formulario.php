<html>
    <DOCTYPE html>
    <html lang="es">
    <!--lang=español-->

    <head>
        <meta charset="UTF-8">
        <meta http-equiv="X-UA-Compatible" content="IE=edge">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>La mejor comida chilena</title>
        <link rel="stylesheet" type="text/css" href="vista_formulariocss.css">

    </head> <!--encabezado, href indica ruta para css, type texto-->

<body>
    <?php
    require_once __DIR__ . '/Formulario.php'; // __DIR__ carpeta del archivo que se esta ejecutando, es para que lo encuentre.

    $vista = new Formulario();
    $vista->inicio("recepcion_datos.php");
    $vista->campoTexto("nombre", "First_Name", ["maxlength" => "15", "style" => "text-transform:uppercase"]);
    $vista->campoTexto("apellido", "Second_name");
    $vista->campoTexto("rut", "Rut");
    $vista->campoTexto("menu", "Menú", ["required" => "required", "placeholder" => "Ej: Lomo saltado, Pasta con pesto, etc."]);
    $vista->campoTexto("dia_hora", "Día y Hora", ["required" => "required", "placeholder" => "Ej: Lunes, 13:00"]);
    $vista->botonEnvio("Confirmar Reserva");
    $vista->fin();
    ?>
    <div>
    <a href="pagina_restaurante_1.html" class='btn btn-primary '>salir</a>
    </div>
    <div>
    <a href="vista_confirmacion_reserva.php" class='btn btn-primary '>ver reserva</a>
    </div>
    <!--Una vez que el usuario envía el formulario, la información de la reserva (nombre, menú, día, etc.) <br>
    debería procesarse y, lo más común, guardarse en una base de datos.-->
</body>

</html>