
import os

from dotenv import load_dotenv
from vanna import Agent
from vanna.core.registry import ToolRegistry
from vanna.core.user import RequestContext, User, UserResolver
from vanna.integrations.local.agent_memory import DemoAgentMemory
from vanna.integrations.mysql import MySQLRunner
from vanna.integrations.ollama import OllamaLlmService
from vanna.tools import RunSqlTool
from vanna.tools.agent_memory import (
    SaveQuestionToolArgsTool,
    SaveTextMemoryTool,
    SearchSavedCorrectToolUsesTool,
)

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "meesho_db")

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:4b")
OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

# ==========================================
# 2. CONFIGURE OLLAMA LLM
# ==========================================

llm = OllamaLlmService(
    model=OLLAMA_MODEL,
    host=OLLAMA_HOST
)

# ==========================================
# 3. CONFIGURE MYSQL DATABASE
# ==========================================

mysql_runner = MySQLRunner(
    host=DB_HOST,
    database=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
    port=DB_PORT
)

db_tool = RunSqlTool(
    sql_runner=mysql_runner
)

# ==========================================
# 4. CONFIGURE AGENT MEMORY
# ==========================================

agent_memory = DemoAgentMemory(
    max_items=1000
)

# ==========================================
# 5. REGISTER TOOLS
# ==========================================

tools = ToolRegistry()

tools.register_local_tool(
    db_tool,
    access_groups=["admin", "user"]
)

tools.register_local_tool(
    SaveQuestionToolArgsTool(),
    access_groups=["admin"]
)

tools.register_local_tool(
    SearchSavedCorrectToolUsesTool(),
    access_groups=["admin", "user"]
)

tools.register_local_tool(
    SaveTextMemoryTool(),
    access_groups=["admin", "user"]
)

# ==========================================
# 6. USER AUTHENTICATION
# ==========================================

class SimpleUserResolver(UserResolver):

    async def resolve_user(
        self,
        request_context: RequestContext
    ) -> User:

        return User(
            id="local_admin",
            email="admin@localhost",
            group_memberships=["admin", "user"]
        )


user_resolver = SimpleUserResolver()

# ==========================================
# 7. CREATE VANNA AGENT
# ==========================================

agent = Agent(
    llm_service=llm,
    tool_registry=tools,
    user_resolver=user_resolver,
    agent_memory=agent_memory
)

print("Vanna AI configured successfully!")
print("LLM Model:", OLLAMA_MODEL)
print("Database:", DB_NAME)
print("MySQL Table: meesho_sales_table")


# ==========================================
# 8. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    print("\nVanna AI setup completed!")
    print("Ollama Host:", OLLAMA_HOST)
    print("Database:", DB_NAME)
