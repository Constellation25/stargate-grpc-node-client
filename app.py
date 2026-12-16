from fastapi import FastAPI
app=FastAPI(title='stargate-grpc-node-client')
@app.get('/api/health')
def h(): return {'status':'ok','node':'stargate-grpc-node-client'}
