import unittest
import json
from impl.user_impl import UserManager
from impl.team_impl import TeamManager
from impl.project_board_impl import ProjectBoardManager

class TestUserManager(unittest.TestCase):
    def setUp(self):
        # Clear users db for test isolation
        import os
        db_path = os.path.join(os.path.dirname(__file__), 'db', 'users.json')
        if os.path.exists(db_path):
            os.remove(db_path)
        self.um = UserManager()

    def test_create_and_list_user(self):
        req = json.dumps({'name': 'alice', 'display_name': 'Alice'})
        resp = self.um.create_user(req)
        self.assertIn('id', json.loads(resp))
        users = json.loads(self.um.list_users())
        self.assertEqual(users[0]['name'], 'alice')

    def test_duplicate_user(self):
        req = json.dumps({'name': 'bob', 'display_name': 'Bob'})
        self.um.create_user(req)
        with self.assertRaises(ValueError):
            self.um.create_user(req)

class TestTeamManager(unittest.TestCase):
    def setUp(self):
        import os
        db_path = os.path.join(os.path.dirname(__file__), 'db', 'teams.json')
        if os.path.exists(db_path):
            os.remove(db_path)
        self.tm = TeamManager()

    def test_create_and_list_team(self):
        req = json.dumps({'name': 'devs', 'description': 'Developers', 'admin': 'adminid'})
        resp = self.tm.create_team(req)
        self.assertIn('id', json.loads(resp))
        teams = json.loads(self.tm.list_teams())
        self.assertEqual(teams[0]['name'], 'devs')

class TestProjectBoardManager(unittest.TestCase):
    def setUp(self):
        import os
        # Clear all relevant db files for test isolation
        for fname in ['boards.json', 'tasks.json', 'teams.json']:
            db_path = os.path.join(os.path.dirname(__file__), 'db', fname)
            if os.path.exists(db_path):
                os.remove(db_path)
        self.pm = ProjectBoardManager()
        # Create a team and board for testing
        from impl.team_impl import TeamManager
        self.tm = TeamManager()
        team_id = json.loads(self.tm.create_team(json.dumps({'name': 'qa', 'description': 'QA', 'admin': 'adminid'})))['id']
        self.board_id = json.loads(self.pm.create_board(json.dumps({'name': 'Sprint1', 'description': 'Sprint', 'team_id': team_id})))['id']

    def test_add_task(self):
        req = json.dumps({'title': 'Task1', 'description': 'desc', 'user_id': 'uid', 'board_id': self.board_id})
        resp = self.pm.add_task(req)
        self.assertIn('id', json.loads(resp))

    def test_close_board_with_incomplete_task(self):
        req = json.dumps({'title': 'Task2', 'description': 'desc', 'user_id': 'uid', 'board_id': self.board_id})
        self.pm.add_task(req)
        with self.assertRaises(ValueError):
            self.pm.close_board(json.dumps({'id': self.board_id}))

if __name__ == '__main__':
    unittest.main()
