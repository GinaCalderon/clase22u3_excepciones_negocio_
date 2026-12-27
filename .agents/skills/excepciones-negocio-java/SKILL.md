---
name: excepciones-negocio-java
description: Aplica buenas practicas de excepciones de negocio, validaciones defensivas y manejo centralizado de errores en proyectos Java.
---

# Skill: Excepciones de Negocio en Java

## Objetivo

Establecer buenas practicas para gestionar excepciones de negocio y validar operaciones en aplicaciones Java.

## 1. Excepciones de dominio

- Utilizar excepciones concretas para representar situaciones propias del negocio.
- Cada excepcion debe proporcionar un codigo de error mediante `codigoError` cuando corresponda.
- Conservar constructores, mensajes descriptivos y getters necesarios.
- Evitar utilizar `throw new Exception("...")` para errores especificos.

## 2. Validaciones defensivas tempranas

- Validar los datos de entrada antes de ejecutar una operacion.
- Comprobar valores nulos o vacios.
- Verificar que las cantidades y precios sean mayores que cero.
- Lanzar `DatosPedidoInvalidosException` cuando los datos no cumplan las precondiciones.
- Validar las reglas de negocio despues de comprobar los datos de entrada.
- Lanzar excepciones especificas, como `StockInsuficienteException`, cuando no se cumpla una regla de negocio.

## 3. Control centralizado de errores

- Centralizar el manejo de excepciones en un controlador.
- Capturar primero las excepciones mas especificas y despues las generales.
- Diferenciar errores de entrada, conflictos de negocio y errores de procesamiento.
- Utilizar respuestas apropiadas:
  - 200: operacion exitosa.
  - 400: datos invalidos.
  - 409: conflicto por stock insuficiente.
  - 422: error general de negocio.
- No exponer trazas internas ni informacion sensible al usuario.

## 4. Practicas prohibidas

- No dejar bloques `catch` vacios.
- No capturar `Throwable` ni `Error` para manejar errores comunes.
- No utilizar `throw new Exception(...)` como sustituto de excepciones especificas.
- No ocultar errores ni ignorar excepciones inesperadamente.

## 5. Verificacion

Antes de finalizar una implementacion:

1. Revisar las validaciones defensivas.
2. Comprobar que se utilizan excepciones concretas.
3. Verificar el orden de captura de excepciones.
4. Compilar y ejecutar las pruebas.
5. Confirmar que los mensajes y codigos de error sean correctos.
