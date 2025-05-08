import logging
import os
from typing import Dict, List, Optional, Any

import asana
from asana.rest import ApiException
from app.plugin.cloud_logger import CloudLogger

cloud_logger = CloudLogger()

class AsanaClient:
    """
    Asana APIを使用してタスクを管理するためのクライアント
    公式asanaライブラリを使用
    """
    
    def __init__(self, access_token=None):
        """
        AsanaClientの初期化
        
        Args:
            access_token (str, optional): Asana APIのパーソナルアクセストークン
                                         指定しない場合は環境変数から取得
        """
        self.access_token = access_token or os.getenv("ASANA_ACCESS_TOKEN")
        if not self.access_token:
            raise ValueError("Asana access token is not provided")
            
        # asanaクライアントの初期化（v5）
        self.configuration = asana.Configuration()
        self.configuration.access_token = self.access_token
        self.api_client = asana.ApiClient(self.configuration)
        self.logger = logging.getLogger(__name__)
    
    def get_workspaces(self):
        """
        利用可能なワークスペースの一覧を取得
        
        Returns:
            list: ワークスペースのリスト
        """
        try:
            workspaces_api = asana.WorkspacesApi(self.api_client)
            opts = {}
            return list(workspaces_api.get_workspaces(opts))
        except ApiException as e:
            cloud_logger.log_exception(e)
            raise
    
    def get_projects(self, workspace_gid):
        """
        指定したワークスペース内のプロジェクト一覧を取得
        
        Args:
            workspace_gid (str): ワークスペースのGID
            
        Returns:
            list: プロジェクトのリスト
        """
        try:
            projects_api = asana.ProjectsApi(self.api_client)
            opts = {
                "workspace": workspace_gid
            }
            return list(projects_api.get_projects(opts))
        except ApiException as e:
            cloud_logger.log_exception(e)
            raise
    
    def create_task(self, project_gid, name, notes=None, due_on=None, assignee=None):
        """
        指定したプロジェクトに新しいタスクを作成
        
        Args:
            project_gid (str): タスクを作成するプロジェクトのGID
            name (str): タスクの名前
            notes (str, optional): タスクの詳細説明
            due_on (str, optional): タスクの期限（YYYY-MM-DD形式）
            assignee (str, optional): タスクの担当者のGID
            
        Returns:
            dict: 作成されたタスクの情報
        """
        tasks_api = asana.TasksApi(self.api_client)
        
        data = {
            "name": name,
            "projects": [project_gid]
        }
        
        if notes:
            data["notes"] = notes
        if due_on:
            data["due_on"] = due_on
        if assignee:
            data["assignee"] = assignee
        
        body = {
            "data": data
        }
        
        try:
            opts = {}
            task = tasks_api.create_task(body, opts)
            self.logger.info(f"タスク '{name}' が正常に作成されました")
            return task
        except ApiException as e:
            cloud_logger.log_exception(e)
            raise
    
    def get_tasks(self, project_gid):
        """
        指定したプロジェクト内のタスク一覧を取得
        
        Args:
            project_gid (str): プロジェクトのGID
            
        Returns:
            list: タスクのリスト
        """
        try:
            tasks_api = asana.TasksApi(self.api_client)
            opts = {}
            return list(tasks_api.get_tasks_for_project(project_gid, opts))
        except ApiException as e:
            cloud_logger.log_exception(e)
            raise
    
    def update_task(self, task_gid, **task_data):
        """
        既存のタスクを更新
        
        Args:
            task_gid (str): 更新するタスクのGID
            **task_data: 更新するタスクのデータ（name, notes, due_on, completed など）
            
        Returns:
            dict: 更新されたタスクの情報
        """
        try:
            tasks_api = asana.TasksApi(self.api_client)
            body = {
                "data": task_data
            }
            opts = {}
            task = tasks_api.update_task(body, task_gid, opts)
            self.logger.info(f"タスク '{task_gid}' が正常に更新されました")
            return task
        except ApiException as e:
            cloud_logger.log_exception(e)
            raise
    
    def delete_task(self, task_gid):
        """
        タスクを削除
        
        Args:
            task_gid (str): 削除するタスクのGID
            
        Returns:
            bool: 削除が成功したかどうか
        """
        try:
            tasks_api = asana.TasksApi(self.api_client)
            tasks_api.delete_task(task_gid)
            self.logger.info(f"タスク '{task_gid}' が正常に削除されました")
            return True
        except ApiException as e:
            cloud_logger.log_exception(e)
            raise


def create_checklist_request_task(
    company_name: str, 
    user_name: str, 
    user_email: str, 
    departments: str, 
    position: str, 
    phone: str, 
    list_name: str, 
    description: str, 
    law_regulation_text: str
) -> Dict[str, Any]:
    """
    チェックリスト作成リクエストをAsanaタスクとして登録する
    
    Args:
        company_name: 企業名
        user_name: ユーザー名
        user_email: メールアドレス
        departments: 部署名
        position: 役職
        phone: 電話番号
        list_name: リスト名
        description: 詳細
        law_regulation_text: 対象法令/細則
        
    Returns:
        Dict[str, Any]: 作成されたタスクの情報
    """
    try:
        client = AsanaClient()
        
        # プロジェクトIDを環境変数から取得
        project_gid = os.getenv("ASANA_CHECKLIST_PROJECT_ID")
        if not project_gid:
            raise ValueError("ASANA_CHECKLIST_PROJECT_ID is not set in environment variables")
        
        # タスク名を設定
        task_name = f"{company_name} - {list_name}"
        
        # タスクの詳細説明を作成
        notes = f"""
チェックリストの作成リクエストがありました

企業名: {company_name}
氏名: {user_name}
Email: {user_email}
部署名: {departments}
役職: {position}
電話番号: {phone}

リスト名: {list_name}
詳細: {description}
対象法令/細則: {law_regulation_text}
        """
        
        # タスクを作成
        task = client.create_task(
            project_gid=project_gid,
            name=task_name,
            notes=notes
        )
        
        return task
    except Exception as e:
        cloud_logger.log_exception(e)
        raise