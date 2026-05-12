use [K-DST]
GO

SELECT * 
FROM Catalogo.Cancion
go

SELECT * 
FROM Catalogo.Album
go

--Consultar Canciones
CREATE PROCEDURE SP_ConsultarCanciones
AS
BEGIN

    SELECT 
        idCancion,
        tituloCancion,
        duracionCancion,
        idAlbum,
        idArtista
    FROM Catalogo.Cancion

END
GO

--Insertar Canciones
CREATE PROCEDURE SP_InsertarCancion

    @IDCancion INT,
    @NombreCancion VARCHAR(100),
    @DuracionCancion TIME,
    @IDAlbum INT,
    @IDArtista INT

AS
BEGIN

    INSERT INTO Catalogo.Cancion
    (
        idCancion,
        tituloCancion,
        duracionCancion,
        idAlbum,
        idArtista
    )
    VALUES
    (
        @IDCancion,
        @NombreCancion,
        @DuracionCancion,
        @IDAlbum,
        @IDArtista
    )

END
GO

ALTER PROCEDURE SP_InsertarCancion

    @tituloCancion VARCHAR(100),
    @duracionCancion TIME,
    @idAlbum INT,
    @idArtista INT

AS
BEGIN

    INSERT INTO Catalogo.Cancion
    (
        tituloCancion,
        duracionCancion,
        idAlbum,
        idArtista
    )
    VALUES
    (
        @tituloCancion,
        @duracionCancion,
        @idAlbum,
        @idArtista
    )

END
GO

--Actualizar Canciones
CREATE PROCEDURE SP_ActualizarCancion

    @IDCancion INT,
    @NombreCancion VARCHAR(100),
    @Duracion TIME,
    @IDAlbum INT,
    @IDArtista INT

AS
BEGIN

    UPDATE Catalogo.Cancion
    SET
        tituloCancion = @NombreCancion,
        duracionCancion = @Duracion,
        idAlbum = @IDAlbum,
        idArtista = @IDArtista
    WHERE IDCancion = @IDCancion

END
GO

--Eliminar Cancion
CREATE PROCEDURE SP_EliminarCancion

    @IDCancion INT

AS
BEGIN

    DELETE FROM Catalogo.Cancion
    WHERE IDCancion = @IDCancion

END
GO

USE [K-DST]
GO

SELECT name
FROM sys.database_principals
WHERE type IN ('S','U')
go

GRANT EXECUTE ON SP_ConsultarCanciones TO pygrupo1
GO

GRANT EXECUTE ON SP_InsertarCancion TO pygrupo1
GO

GRANT EXECUTE ON SP_ActualizarCancion TO pygrupo1
GO

GRANT EXECUTE ON SP_EliminarCancion TO pygrupo1
GO

