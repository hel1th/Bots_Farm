def main():
    print("Hello from bots-farm!")


@app.exception_handler(AppBaseException)
async def app_base_exception_handler(request, exc: AppBaseException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message},
    )


if __name__ == "__main__":
    main()
