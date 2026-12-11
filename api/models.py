# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AseBanca(models.Model):
    ban_id = models.AutoField(primary_key=True, db_comment='Id')
    ban_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'ase_banca'


class AseCategoriaGasto(models.Model):
    catgas_id = models.AutoField(primary_key=True, db_comment='Id')
    catgas_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'ase_categoria_gasto'


class AseCategoriaIngreso(models.Model):
    cating_id = models.AutoField(primary_key=True, db_comment='Id')
    cating_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'ase_categoria_ingreso'


class AseCliente(models.Model):
    cli_id = models.AutoField(primary_key=True, db_comment='Id')
    cli_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cli_apellidomaterno = models.CharField(db_column='cli_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    cli_apellidopaterno = models.CharField(db_column='cli_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    cli_fksexo = models.ForeignKey('AseSexo', models.DO_NOTHING, db_column='cli_fksexo', db_comment='Sexo')

    class Meta:
        managed = False
        db_table = 'ase_cliente'


class AseCuenta(models.Model):
    cue_id = models.AutoField(primary_key=True, db_comment='Id')
    cue_nombre = models.CharField(max_length=255, blank=True, null=True)
    cue_fkusuario = models.ForeignKey('AseUsuario', models.DO_NOTHING, db_column='cue_fkusuario', db_comment='Usuario')
    cue_saldoinicial = models.DecimalField(db_column='cue_saldoInicial', max_digits=12, decimal_places=2, db_comment='SaldoInicial')  # Field name made lowercase.
    cue_saldoactual = models.DecimalField(db_column='cue_saldoActual', max_digits=12, decimal_places=2, db_comment='SaldoActual')  # Field name made lowercase.
    cue_fkbanca = models.ForeignKey(AseBanca, models.DO_NOTHING, db_column='cue_fkbanca', db_comment='Banca')

    class Meta:
        managed = False
        db_table = 'ase_cuenta'


class AseFormaDePago(models.Model):
    fordepag_id = models.AutoField(primary_key=True, db_comment='Id')
    fordepag_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'ase_forma_de_pago'


class AseGasto(models.Model):
    gas_id = models.AutoField(primary_key=True, db_comment='Id')
    gas_concepto = models.CharField(max_length=255, db_comment='Concepto')
    gas_valor = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Valor')
    gas_fecha = models.DateField(db_comment='Fecha')
    gas_fkcategoria = models.ForeignKey(AseCategoriaGasto, models.DO_NOTHING, db_column='gas_fkcategoria', db_comment='Categoria')
    gas_fkformapago = models.ForeignKey(AseFormaDePago, models.DO_NOTHING, db_column='gas_fkformaPago', db_comment='FormaPago')  # Field name made lowercase.
    gas_fkcuenta = models.ForeignKey(AseCuenta, models.DO_NOTHING, db_column='gas_fkcuenta', db_comment='Cuenta')

    class Meta:
        managed = False
        db_table = 'ase_gasto'


class AseIngreso(models.Model):
    ing_id = models.AutoField(primary_key=True, db_comment='Id')
    ing_concepto = models.CharField(max_length=255, db_comment='Concepto')
    ing_valor = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Valor')
    ing_fecha = models.DateField(db_comment='Fecha')
    ing_fkcategoria = models.ForeignKey(AseCategoriaIngreso, models.DO_NOTHING, db_column='ing_fkcategoria', db_comment='Categoria')
    ing_fkformapago = models.ForeignKey(AseFormaDePago, models.DO_NOTHING, db_column='ing_fkformaPago', db_comment='FormaPago')  # Field name made lowercase.
    ing_fkcuenta = models.ForeignKey(AseCuenta, models.DO_NOTHING, db_column='ing_fkcuenta', db_comment='Cuenta')

    class Meta:
        managed = False
        db_table = 'ase_ingreso'


class AseMetaAhorro(models.Model):
    metaho_id = models.AutoField(primary_key=True, db_comment='Id')
    metaho_meta = models.CharField(max_length=255, db_comment='Meta')
    metaho_montoobjetivo = models.DecimalField(db_column='metaho_montoObjetivo', max_digits=12, decimal_places=2, db_comment='MontoObjetivo')  # Field name made lowercase.
    metaho_fechainicio = models.DateField(db_column='metaho_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    metaho_fechalimite = models.DateField(db_column='metaho_fechaLimite', db_comment='FechaLimite')  # Field name made lowercase.
    metaho_fkcuenta = models.ForeignKey(AseCuenta, models.DO_NOTHING, db_column='metaho_fkcuenta', db_comment='Cuenta')

    class Meta:
        managed = False
        db_table = 'ase_meta_ahorro'


class AseSexo(models.Model):
    sex_id = models.AutoField(primary_key=True, db_comment='Id')
    sex_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'ase_sexo'


class AseUsuario(models.Model):
    usu_id = models.AutoField(primary_key=True, db_comment='Id')
    usu_nombre = models.CharField(max_length=255, db_comment='Nombre')
    usu_contrasenia = models.CharField(max_length=255, db_comment='Contrasenia')
    usu_fkcliente = models.ForeignKey(AseCliente, models.DO_NOTHING, db_column='usu_fkcliente', db_comment='Cliente')

    class Meta:
        managed = False
        db_table = 'ase_usuario'
