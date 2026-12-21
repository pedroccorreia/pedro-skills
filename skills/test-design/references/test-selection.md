# Choosing the Smallest Honest Test Surface
- **Pure domain / parser / state logic**: Fast table-driven unit or property-based tests against the module's public function/type.
- **Database queries, migrations, serialization**: Real local DB / container integration test (mocked SQL strings prove nothing about SQL semantics or constraints).
- **Cross-service HTTP/gRPC/MCP**: Schema/contract validation plus black-box handler test through the real router/middleware stack.
