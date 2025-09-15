<html>

<body>

    <h1 class="text-left">Buen Día, su reserva es,</h1>// <!--imprime en pantalla nombre,apellido, rut, hora-->
    <p><?php echo $nombre . ' ' . $apellido . " " . $rut . " " . $hora_registrada; ?></p>
    <input type="text" name="menu"><br>
    <input type="text" name="dia, hora"><br>
    <a href="index.php" class='btn btn-primary '>salir</a>
</body>

</html>