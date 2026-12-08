import time

class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        response = self.get_response(request)
        duration = time.time() - start_time

        #print the logging information to the console
        print(
            f"Request Method: {request.method}, "
            f"Request Path: {request.path},"
            f"Response Status Code: {response.status_code},"
            f"Duration: {duration:.3f} seconds"
        )
        return response
