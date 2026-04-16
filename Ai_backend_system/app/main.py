from fastapi import FastAPI


app =FastAPI(

    title="AI_backend_sysytem",
    version="1.0.0",
    description="project with llm,RAG,MCP,docker,k8s,git-ci/cd"
)


@app.get('/health')

def health_check():
    return{

        "status":'ok',
        "version":"1.0.0",
        "message":"server is running"
    }

@app.get('/api/v1/test')

def test():
    return{"message":"api is working "}