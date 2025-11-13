import pytest
from httpx import AsyncClient, ASGITransport
from main import app, init_db, get_conn


@pytest.fixture(scope="module", autouse=True)
def setup_db():
    init_db()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks")
    conn.commit()
    conn.close()


@pytest.mark.asyncio
async def test_create_task():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post(
            "/tasks/new",
            data={
                "title": "Test Task",
                "description": "Testing create functionality",
                "due_date": "2025-11-20",
                "status": "pending",
            },
        )
        assert response.status_code == 303

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks WHERE title = ?", ("Test Task",))
    row = cur.fetchone()
    assert row is not None
    conn.close()


@pytest.mark.asyncio
async def test_list_tasks():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/")
        assert response.status_code == 200
        assert "Test Task" in response.text


@pytest.mark.asyncio
async def test_edit_task():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id FROM tasks WHERE title = ?", ("Test Task",))
    task_id = cur.fetchone()[0]
    conn.close()

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post(
            f"/tasks/{task_id}/edit",
            data={
                "title": "Updated Task",
                "description": "Updated via test",
                "due_date": "2025-12-01",
                "status": "completed",
            },
        )
        assert response.status_code == 303

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT title, status FROM tasks WHERE id = ?", (task_id,))
    row = cur.fetchone()
    assert row[0] == "Updated Task"
    assert row[1] == "completed"
    conn.close()


@pytest.mark.asyncio
async def test_delete_task():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id FROM tasks WHERE title = ?", ("Updated Task",))
    task_id = cur.fetchone()[0]
    conn.close()

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post(f"/tasks/{task_id}/delete")
        assert response.status_code == 303

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    assert cur.fetchone() is None
    conn.close()
