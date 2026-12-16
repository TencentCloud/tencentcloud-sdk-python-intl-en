# -*- coding: utf8 -*-
# Copyright (c) 2017-2025 Tencent. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.



from tencentcloud.common.abstract_client_async import AbstractClient
from tencentcloud.databuddy.v20260715 import models
from typing import Dict


class DatabuddyClient(AbstractClient):
    _apiVersion = '2026-07-15'
    _endpoint = 'databuddy.intl.tencentcloudapi.com'
    _service = 'databuddy'

    async def AddConsoleUsers(
            self,
            request: models.AddConsoleUsersRequest,
            opts: Dict = None,
    ) -> models.AddConsoleUsersResponse:
        """
        This API is used to add a console user. It is a console-level API and can only be called in the central region: pass in ap-guangzhou for the China site and ap-singapore for the international site. If it is called in other regions, UnsupportedRegion will be returned.
        """
        
        kwargs = {}
        kwargs["action"] = "AddConsoleUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddConsoleUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddWorkspaceGroups(
            self,
            request: models.AddWorkspaceGroupsRequest,
            opts: Dict = None,
    ) -> models.AddWorkspaceGroupsResponse:
        """
        This API is used to add a workspace user group.
        """
        
        kwargs = {}
        kwargs["action"] = "AddWorkspaceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddWorkspaceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddWorkspaceUsers(
            self,
            request: models.AddWorkspaceUsersRequest,
            opts: Dict = None,
    ) -> models.AddWorkspaceUsersResponse:
        """
        This API is used to create user groups.
        """
        
        kwargs = {}
        kwargs["action"] = "AddWorkspaceUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddWorkspaceUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BatchAttachAssetTag(
            self,
            request: models.BatchAttachAssetTagRequest,
            opts: Dict = None,
    ) -> models.BatchAttachAssetTagResponse:
        """
        This API is used to tag multiple assets in batches, process them independently by asset dimension, and support simultaneous updates of asset-level tags and field-level tags.
        """
        
        kwargs = {}
        kwargs["action"] = "BatchAttachAssetTag"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BatchAttachAssetTagResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAnalysisSpace(
            self,
            request: models.CreateAnalysisSpaceRequest,
            opts: Dict = None,
    ) -> models.CreateAnalysisSpaceResponse:
        """
        This API is used to create an analysis space and bind four types of resources: TABLE, SEMANTIC_MODEL, ENTITY, and LOGICAL_VIEW. The backend validates the format of ResourceId and the validity of upstream resources by resource type. If the creation succeeds, AnalysisSpaceId is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAnalysisSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAnalysisSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCatalog(
            self,
            request: models.CreateCatalogRequest,
            opts: Dict = None,
    ) -> models.CreateCatalogResponse:
        """
        This API is used to create a data catalog.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCatalog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCatalogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateConsoleGroup(
            self,
            request: models.CreateConsoleGroupRequest,
            opts: Dict = None,
    ) -> models.CreateConsoleGroupResponse:
        """
        This API is used to create a console user group. This is a console-level API and can only be called in central regions: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateConsoleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateConsoleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateExperiment(
            self,
            request: models.CreateExperimentRequest,
            opts: Dict = None,
    ) -> models.CreateExperimentResponse:
        """
        This API is used to create an experiment. An experiment is a container for MLflow training tracking, used to hold training run records and logged models. It supports five types: MACHINE_LEARNING/CLASSIFICATION/REGRESSION/FORECASTING/AGENT. For AutoML types (classification/regression/time-series forecasting), AutoMlConf and TrainingData must also be passed in.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateExperiment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateExperimentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateFile(
            self,
            request: models.CreateFileRequest,
            opts: Dict = None,
    ) -> models.CreateFileResponse:
        """
        This API is used to create a file (Notebook, SQL, Python, etc.) in the workspace file tree of Studio (unified development IDE). After successful creation, the complete metadata of the file is returned.

        **Prerequisites**
        1. The workspace corresponding to `WorkspaceId` exists, and the caller is a member of the workspace;
        2. The parent folder corresponding to `ParentFolderPath` must exist, and the caller must have write permission on it (pass `/` for the root directory);
        3. `FileName` must be unique within the same parent folder (including the file extension);
        4. The extension of `FileName` must match `FileType` (`.ipynb` ↔ `NOTEBOOK_FILE`, `.sql` ↔ `SQL_FILE`);
        5. To create a file with content, pass the content through `Storage` (for large files, use COS transfer; for small files, put the content in `Storage.Content`).
        """
        
        kwargs = {}
        kwargs["action"] = "CreateFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateFolder(
            self,
            request: models.CreateFolderRequest,
            opts: Dict = None,
    ) -> models.CreateFolderResponse:
        """
        Create a folder
        """
        
        kwargs = {}
        kwargs["action"] = "CreateFolder"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateFolderResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateLocation(
            self,
            request: models.CreateLocationRequest,
            opts: Dict = None,
    ) -> models.CreateLocationResponse:
        """
        This API is used to create a storage location.
        Use case: This API is used to create a new storage location in a data lake warehouse.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateLocation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateLocationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateModel(
            self,
            request: models.CreateModelRequest,
            opts: Dict = None,
    ) -> models.CreateModelResponse:
        """
        This API is used to create a model.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateModelVersion(
            self,
            request: models.CreateModelVersionRequest,
            opts: Dict = None,
    ) -> models.CreateModelVersionResponse:
        """
        This API is used to create a model version.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateModelVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateModelVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateQuery(
            self,
            request: models.CreateQueryRequest,
            opts: Dict = None,
    ) -> models.CreateQueryResponse:
        """
        This API is used to create a SQL script.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateQuery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateQueryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateScheduledTask(
            self,
            request: models.CreateScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.CreateScheduledTaskResponse:
        """
        This API is used to create a scheduled task.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSchema(
            self,
            request: models.CreateSchemaRequest,
            opts: Dict = None,
    ) -> models.CreateSchemaResponse:
        """
        This API is used to create a schema.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSchema"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSchemaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTags(
            self,
            request: models.CreateTagsRequest,
            opts: Dict = None,
    ) -> models.CreateTagsResponse:
        """
        This API is used to create tags and supports creating tags and their tag values in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVolume(
            self,
            request: models.CreateVolumeRequest,
            opts: Dict = None,
    ) -> models.CreateVolumeResponse:
        """
        This API is used to create a volume.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVolume"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVolumeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateWorkflow(
            self,
            request: models.CreateWorkflowRequest,
            opts: Dict = None,
    ) -> models.CreateWorkflowResponse:
        """
        This API is used to create a workflow.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateWorkflow"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateWorkflowResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateWorkspace(
            self,
            request: models.CreateWorkspaceRequest,
            opts: Dict = None,
    ) -> models.CreateWorkspaceResponse:
        """
        This API is used to create a workspace. This is a console-level API and can only be called in central regions: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateWorkspace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateWorkspaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateWorkspaceRole(
            self,
            request: models.CreateWorkspaceRoleRequest,
            opts: Dict = None,
    ) -> models.CreateWorkspaceRoleResponse:
        """
        Creates a workspace role
        """
        
        kwargs = {}
        kwargs["action"] = "CreateWorkspaceRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateWorkspaceRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAnalysisSpace(
            self,
            request: models.DeleteAnalysisSpaceRequest,
            opts: Dict = None,
    ) -> models.DeleteAnalysisSpaceResponse:
        """
        This API is used to delete an analysis space (soft delete). AnalysisSpaceId can be obtained through CreateAnalysisSpace, ListAnalysisSpaces, or GetAnalysisSpace.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAnalysisSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAnalysisSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCatalog(
            self,
            request: models.DeleteCatalogRequest,
            opts: Dict = None,
    ) -> models.DeleteCatalogResponse:
        """
        This API is used to delete a catalog.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCatalog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCatalogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCompute(
            self,
            request: models.DeleteComputeRequest,
            opts: Dict = None,
    ) -> models.DeleteComputeResponse:
        """
        This API is used to delete a compute resource.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCompute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteComputeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteConsoleGroups(
            self,
            request: models.DeleteConsoleGroupsRequest,
            opts: Dict = None,
    ) -> models.DeleteConsoleGroupsResponse:
        """
        This API is used to delete a console user group. This is a console-level API and can only be called in the central region: for the China site, pass in `ap-guangzhou`; for the international site, pass in `ap-singapore`. Calling this API in other regions will return `UnsupportedRegion`.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteConsoleGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteConsoleGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteFile(
            self,
            request: models.DeleteFileRequest,
            opts: Dict = None,
    ) -> models.DeleteFileResponse:
        """
        This API is used to move a file to the recycle bin (soft delete) and clear the version records and execution result snapshots of the file.

        **Prerequisites**
        1. The file corresponding to `FileId` must exist and be in the active state;
        2. The caller must have the delete permission on the file;
        3. The file is not referenced by any workflow task.

        **Error codes (the Module is `Studio` for all)**

        | Error Code | InnerCode | Description | Suggestion |
        | --- | --- | --- | --- |
        | `MissingParameter.WorkspaceId` | 1030001 | `WorkspaceId` is missing. | Pass in `WorkspaceId`. |
        | `MissingParameter.FileId` | 1030003 | `FileId` is missing. | Pass in `FileId`. |
        | `InvalidParameterValue.FileType` | 1030102 | The value of `FileType` is not supported. | Set `FileType` to `FILE`, `NOTEBOOK_FILE`, or `SQL_FILE`. |
        | `ResourceNotFound.FileNotFound` | 1030203 | The file does not exist or has been deleted. | Check `FileId`. |
        | `ResourceInUse.FileReferencedByTask` | 1030204 | The file is referenced by a workflow task and cannot be deleted. | Remove the reference from the task before deleting the file. |
        | `UnauthorizedOperation.FileDeleteDenied` | 1030303 | You do not have the delete permission on the file. | Contact the file owner or workspace administrator for authorization. |
        | `InternalError` | 1030900 | An internal service error occurred. | Contact support with the RequestId. |
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteFolder(
            self,
            request: models.DeleteFolderRequest,
            opts: Dict = None,
    ) -> models.DeleteFolderResponse:
        """
        Delete folder
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteFolder"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteFolderResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteModel(
            self,
            request: models.DeleteModelRequest,
            opts: Dict = None,
    ) -> models.DeleteModelResponse:
        """
        This API is used to delete a model.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteQuery(
            self,
            request: models.DeleteQueryRequest,
            opts: Dict = None,
    ) -> models.DeleteQueryResponse:
        """
        This API is used to delete a SQL script.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteQuery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteQueryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteScheduledTask(
            self,
            request: models.DeleteScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.DeleteScheduledTaskResponse:
        """
        This API is used to delete a scheduled task.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSchema(
            self,
            request: models.DeleteSchemaRequest,
            opts: Dict = None,
    ) -> models.DeleteSchemaResponse:
        """
        This API is used to delete a schema.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSchema"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSchemaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSemanticModel(
            self,
            request: models.DeleteSemanticModelRequest,
            opts: Dict = None,
    ) -> models.DeleteSemanticModelResponse:
        """
        This API is used to delete a semantic entity (in YAML format).
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSemanticModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSemanticModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTable(
            self,
            request: models.DeleteTableRequest,
            opts: Dict = None,
    ) -> models.DeleteTableResponse:
        """
        This API is used to delete a table.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTable"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTableResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTags(
            self,
            request: models.DeleteTagsRequest,
            opts: Dict = None,
    ) -> models.DeleteTagsResponse:
        """
        This API is used to delete tags in batches. Governance tags are converted to custom tags instead of being physically deleted.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteView(
            self,
            request: models.DeleteViewRequest,
            opts: Dict = None,
    ) -> models.DeleteViewResponse:
        """
        This API is used to delete a view.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteView"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteViewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVolume(
            self,
            request: models.DeleteVolumeRequest,
            opts: Dict = None,
    ) -> models.DeleteVolumeResponse:
        """
        This API is used to delete a data volume.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVolume"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVolumeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteWorkflow(
            self,
            request: models.DeleteWorkflowRequest,
            opts: Dict = None,
    ) -> models.DeleteWorkflowResponse:
        """
        Deletes a workflow
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteWorkflow"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteWorkflowResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteWorkspace(
            self,
            request: models.DeleteWorkspaceRequest,
            opts: Dict = None,
    ) -> models.DeleteWorkspaceResponse:
        """
        Delete a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteWorkspace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteWorkspaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteWorkspaceRole(
            self,
            request: models.DeleteWorkspaceRoleRequest,
            opts: Dict = None,
    ) -> models.DeleteWorkspaceRoleResponse:
        """
        Delete a workspace role.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteWorkspaceRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteWorkspaceRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DisableSemanticModel(
            self,
            request: models.DisableSemanticModelRequest,
            opts: Dict = None,
    ) -> models.DisableSemanticModelResponse:
        """
        This API is used to take a semantic entity offline (in YAML format).
        """
        
        kwargs = {}
        kwargs["action"] = "DisableSemanticModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DisableSemanticModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def EnableSemanticModel(
            self,
            request: models.EnableSemanticModelRequest,
            opts: Dict = None,
    ) -> models.EnableSemanticModelResponse:
        """
        This API is used to bring a semantic entity online (in YAML format).
        """
        
        kwargs = {}
        kwargs["action"] = "EnableSemanticModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.EnableSemanticModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportSemanticModel(
            self,
            request: models.ExportSemanticModelRequest,
            opts: Dict = None,
    ) -> models.ExportSemanticModelResponse:
        """
        This API is used to export semantic assets in YAML format.
        """
        
        kwargs = {}
        kwargs["action"] = "ExportSemanticModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportSemanticModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetAnalysisSpace(
            self,
            request: models.GetAnalysisSpaceRequest,
            opts: Dict = None,
    ) -> models.GetAnalysisSpaceResponse:
        """
        This API is used to obtain the details of an analysis space (basic information only, excluding the resource list). To obtain the resource list, call ListAnalysisSpaceResources.
        """
        
        kwargs = {}
        kwargs["action"] = "GetAnalysisSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetAnalysisSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetAssetTags(
            self,
            request: models.GetAssetTagsRequest,
            opts: Dict = None,
    ) -> models.GetAssetTagsResponse:
        """
        This API is used to query the tag information of assets in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "GetAssetTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetAssetTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetCatalog(
            self,
            request: models.GetCatalogRequest,
            opts: Dict = None,
    ) -> models.GetCatalogResponse:
        """
        This API is used to query catalog details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetCatalog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetCatalogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetFile(
            self,
            request: models.GetFileRequest,
            opts: Dict = None,
    ) -> models.GetFileResponse:
        """
        This API is used to obtain file metadata, optionally including file content, and supports reading historical snapshots by version.

        **Prerequisites**
        1. Pass in either `FileId` or `FilePath`, at least one is required. If both are passed in, `FileId` takes precedence;
        2. The corresponding file must exist, and the caller must have read permission on the file;
        3. If `VersionId` is passed in, the version must exist.

        **Error codes (the Module for all is `Studio`)**

        | Error Code | InnerCode | Description | Troubleshooting Suggestion |
        | --- | --- | --- | --- |
        | `MissingParameter.WorkspaceId` | 1030001 | `WorkspaceId` is missing. | Pass in `WorkspaceId`. |
        | `MissingParameter.FileId` | 1030003 | Both `FileId` and `FilePath` are empty. | Pass in either `FileId` or `FilePath`, at least one is required. |
        | `InvalidParameterValue.FileType` | 1030102 | The value of `FileType` is not supported. | Set `FileType` to `FILE`, `NOTEBOOK_FILE`, or `SQL_FILE`. |
        | `ResourceNotFound.FileNotFound` | 1030203 | The file does not exist or has been deleted. | Check `FileId` or `FilePath`. |
        | `ResourceNotFound.FileVersionNotFound` | 1030205 | The specified file version does not exist. | Check `VersionId`, or call `ListFileVersions` to obtain it. |
        | `UnauthorizedOperation.FileReadDenied` | 1030304 | You do not have read permission on the file. | Contact the file owner or workspace administrator for authorization. |
        | `InternalError` | 1030900 | Internal service error. | Contact support with the `RequestId`. |
        """
        
        kwargs = {}
        kwargs["action"] = "GetFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetFolder(
            self,
            request: models.GetFolderRequest,
            opts: Dict = None,
    ) -> models.GetFolderResponse:
        """
        Get folder details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetFolder"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetFolderResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetModel(
            self,
            request: models.GetModelRequest,
            opts: Dict = None,
    ) -> models.GetModelResponse:
        """
        This API is used to obtain model details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetModelVersion(
            self,
            request: models.GetModelVersionRequest,
            opts: Dict = None,
    ) -> models.GetModelVersionResponse:
        """
        This API is used to obtain model version details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetModelVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetModelVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetQuery(
            self,
            request: models.GetQueryRequest,
            opts: Dict = None,
    ) -> models.GetQueryResponse:
        """
        This API is used to obtain SQL script details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetQuery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetQueryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetQueryRun(
            self,
            request: models.GetQueryRunRequest,
            opts: Dict = None,
    ) -> models.GetQueryRunResponse:
        """
        This API is used to obtain the result of an SQL script execution record.
        """
        
        kwargs = {}
        kwargs["action"] = "GetQueryRun"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetQueryRunResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetSchema(
            self,
            request: models.GetSchemaRequest,
            opts: Dict = None,
    ) -> models.GetSchemaResponse:
        """
        This API is used to query schema details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetSchema"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetSchemaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetSemanticModel(
            self,
            request: models.GetSemanticModelRequest,
            opts: Dict = None,
    ) -> models.GetSemanticModelResponse:
        """
        This API is used to query the details of a semantic model.
        """
        
        kwargs = {}
        kwargs["action"] = "GetSemanticModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetSemanticModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetTable(
            self,
            request: models.GetTableRequest,
            opts: Dict = None,
    ) -> models.GetTableResponse:
        """
        This API is used to query table details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetTable"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetTableResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetTables(
            self,
            request: models.GetTablesRequest,
            opts: Dict = None,
    ) -> models.GetTablesResponse:
        """
        This API is used to obtain table metadata in batches. Use case: obtain detailed metadata of tables in batches based on a list of full table names (catalogName.schemaName.tableName). Prerequisites: read permission on the corresponding workspace is required, and only tables in catalogs for which the current workspace has permissions are returned. Permission check: filter tables by obtaining authorized catalog names through getAuthedCatalogNames. Tables that are not within the permission scope are silently skipped. Limitation: FullNames supports a maximum of 20 full table names.
        """
        
        kwargs = {}
        kwargs["action"] = "GetTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetTags(
            self,
            request: models.GetTagsRequest,
            opts: Dict = None,
    ) -> models.GetTagsResponse:
        """
        This API is used to query tag names and tag values in batches by tag ID and value ID. The results correspond to the order of the requested QueryItems.
        """
        
        kwargs = {}
        kwargs["action"] = "GetTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetView(
            self,
            request: models.GetViewRequest,
            opts: Dict = None,
    ) -> models.GetViewResponse:
        """
        This API is used to query view details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetView"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetViewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetVolume(
            self,
            request: models.GetVolumeRequest,
            opts: Dict = None,
    ) -> models.GetVolumeResponse:
        """
        This API is used to get model details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetVolume"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetVolumeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetWorkflow(
            self,
            request: models.GetWorkflowRequest,
            opts: Dict = None,
    ) -> models.GetWorkflowResponse:
        """
        This API is used to query workflow details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetWorkflow"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetWorkflowResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetWorkflowRun(
            self,
            request: models.GetWorkflowRunRequest,
            opts: Dict = None,
    ) -> models.GetWorkflowRunResponse:
        """
        Queries workflow running details.
        """
        
        kwargs = {}
        kwargs["action"] = "GetWorkflowRun"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetWorkflowRunResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetWorkflowTaskRun(
            self,
            request: models.GetWorkflowTaskRunRequest,
            opts: Dict = None,
    ) -> models.GetWorkflowTaskRunResponse:
        """
        Query task execution details
        """
        
        kwargs = {}
        kwargs["action"] = "GetWorkflowTaskRun"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetWorkflowTaskRunResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetWorkspace(
            self,
            request: models.GetWorkspaceRequest,
            opts: Dict = None,
    ) -> models.GetWorkspaceResponse:
        """
        Queries the details of a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "GetWorkspace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetWorkspaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GrantEntityPermission(
            self,
            request: models.GrantEntityPermissionRequest,
            opts: Dict = None,
    ) -> models.GrantEntityPermissionResponse:
        """
        This API is used to grant operation permissions to entities in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "GrantEntityPermission"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GrantEntityPermissionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def KillWorkflowRun(
            self,
            request: models.KillWorkflowRunRequest,
            opts: Dict = None,
    ) -> models.KillWorkflowRunResponse:
        """
        This API is used to terminate a workflow run.
        """
        
        kwargs = {}
        kwargs["action"] = "KillWorkflowRun"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.KillWorkflowRunResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListAnalysisSpaces(
            self,
            request: models.ListAnalysisSpacesRequest,
            opts: Dict = None,
    ) -> models.ListAnalysisSpacesResponse:
        """
        This API is used to query the list of analysis spaces with page-based pagination. Enterprise sharing: visible to all members in the same workspace of the enterprise. The list is sorted by creation time in descending order.
        """
        
        kwargs = {}
        kwargs["action"] = "ListAnalysisSpaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListAnalysisSpacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListCatalogNames(
            self,
            request: models.ListCatalogNamesRequest,
            opts: Dict = None,
    ) -> models.ListCatalogNamesResponse:
        """
        This API is used to query the data catalog name list by page.
        """
        
        kwargs = {}
        kwargs["action"] = "ListCatalogNames"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListCatalogNamesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListCatalogs(
            self,
            request: models.ListCatalogsRequest,
            opts: Dict = None,
    ) -> models.ListCatalogsResponse:
        """
        This API is used to obtain a paginated list of data catalogs.
        """
        
        kwargs = {}
        kwargs["action"] = "ListCatalogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListCatalogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListConsoleGroupUsers(
            self,
            request: models.ListConsoleGroupUsersRequest,
            opts: Dict = None,
    ) -> models.ListConsoleGroupUsersResponse:
        """
        Queries the console user group member list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.
        """
        
        kwargs = {}
        kwargs["action"] = "ListConsoleGroupUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListConsoleGroupUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListConsoleGroups(
            self,
            request: models.ListConsoleGroupsRequest,
            opts: Dict = None,
    ) -> models.ListConsoleGroupsResponse:
        """
        Queries the console user group list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.
        """
        
        kwargs = {}
        kwargs["action"] = "ListConsoleGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListConsoleGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListConsoleRoles(
            self,
            request: models.ListConsoleRolesRequest,
            opts: Dict = None,
    ) -> models.ListConsoleRolesResponse:
        """
        Queries the console role list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.
        """
        
        kwargs = {}
        kwargs["action"] = "ListConsoleRoles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListConsoleRolesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListConsoleUsers(
            self,
            request: models.ListConsoleUsersRequest,
            opts: Dict = None,
    ) -> models.ListConsoleUsersResponse:
        """
        Queries the console user list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.
        """
        
        kwargs = {}
        kwargs["action"] = "ListConsoleUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListConsoleUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListEntityPermissionScopes(
            self,
            request: models.ListEntityPermissionScopesRequest,
            opts: Dict = None,
    ) -> models.ListEntityPermissionScopesResponse:
        """
        This API is used to query entity permission types.
        """
        
        kwargs = {}
        kwargs["action"] = "ListEntityPermissionScopes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListEntityPermissionScopesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListEntityPermissions(
            self,
            request: models.ListEntityPermissionsRequest,
            opts: Dict = None,
    ) -> models.ListEntityPermissionsResponse:
        """
        This API is used to query the list of authorized entities.
        """
        
        kwargs = {}
        kwargs["action"] = "ListEntityPermissions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListEntityPermissionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListEntityTypeMetas(
            self,
            request: models.ListEntityTypeMetasRequest,
            opts: Dict = None,
    ) -> models.ListEntityTypeMetasResponse:
        """
        This API is used to query all supported entity types and their display names.
        """
        
        kwargs = {}
        kwargs["action"] = "ListEntityTypeMetas"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListEntityTypeMetasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListFeatureTables(
            self,
            request: models.ListFeatureTablesRequest,
            opts: Dict = None,
    ) -> models.ListFeatureTablesResponse:
        """
        This API is used to query the feature table list.
        """
        
        kwargs = {}
        kwargs["action"] = "ListFeatureTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListFeatureTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListFiles(
            self,
            request: models.ListFilesRequest,
            opts: Dict = None,
    ) -> models.ListFilesResponse:
        """
        Get the folder and file list
        """
        
        kwargs = {}
        kwargs["action"] = "ListFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListLocations(
            self,
            request: models.ListLocationsRequest,
            opts: Dict = None,
    ) -> models.ListLocationsResponse:
        """
        This API is used to query the storage location list by page.
        Use case: This API is used to query the storage location details list in a data lake warehouse by page, with support for pattern matching and snapshot pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "ListLocations"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListLocationsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListModels(
            self,
            request: models.ListModelsRequest,
            opts: Dict = None,
    ) -> models.ListModelsResponse:
        """
        This API is used to obtain model information by page.
        """
        
        kwargs = {}
        kwargs["action"] = "ListModels"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListModelsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListQueries(
            self,
            request: models.ListQueriesRequest,
            opts: Dict = None,
    ) -> models.ListQueriesResponse:
        """
        This API is used to obtain the SQL script list.
        """
        
        kwargs = {}
        kwargs["action"] = "ListQueries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListQueriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListQueryRuns(
            self,
            request: models.ListQueryRunsRequest,
            opts: Dict = None,
    ) -> models.ListQueryRunsResponse:
        """
        This API is used to obtain all running records of a SQL script.
        """
        
        kwargs = {}
        kwargs["action"] = "ListQueryRuns"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListQueryRunsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListReleasedQueries(
            self,
            request: models.ListReleasedQueriesRequest,
            opts: Dict = None,
    ) -> models.ListReleasedQueriesResponse:
        """
        This API is used to obtain the list of published SQL scripts.
        """
        
        kwargs = {}
        kwargs["action"] = "ListReleasedQueries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListReleasedQueriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListScheduledTaskLogs(
            self,
            request: models.ListScheduledTaskLogsRequest,
            opts: Dict = None,
    ) -> models.ListScheduledTaskLogsResponse:
        """
        This API is used to query the execution record list.
        """
        
        kwargs = {}
        kwargs["action"] = "ListScheduledTaskLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListScheduledTaskLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListScheduledTasks(
            self,
            request: models.ListScheduledTasksRequest,
            opts: Dict = None,
    ) -> models.ListScheduledTasksResponse:
        """
        This API is used to query the scheduled task list in a workspace by page. It supports filtering by SessionType, AnalysisSpaceId, and TaskName. The response contains the complete task details, including SkillIds and MCPIds.
        """
        
        kwargs = {}
        kwargs["action"] = "ListScheduledTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListScheduledTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListSchemaNames(
            self,
            request: models.ListSchemaNamesRequest,
            opts: Dict = None,
    ) -> models.ListSchemaNamesResponse:
        """
        This API is used to query the database name list by page.
        """
        
        kwargs = {}
        kwargs["action"] = "ListSchemaNames"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListSchemaNamesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListSchemas(
            self,
            request: models.ListSchemasRequest,
            opts: Dict = None,
    ) -> models.ListSchemasResponse:
        """
        This API is used to get the schema list.
        """
        
        kwargs = {}
        kwargs["action"] = "ListSchemas"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListSchemasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListSemanticModels(
            self,
            request: models.ListSemanticModelsRequest,
            opts: Dict = None,
    ) -> models.ListSemanticModelsResponse:
        """
        This API is used to query the list of semantic models.
        """
        
        kwargs = {}
        kwargs["action"] = "ListSemanticModels"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListSemanticModelsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListTableNames(
            self,
            request: models.ListTableNamesRequest,
            opts: Dict = None,
    ) -> models.ListTableNamesResponse:
        """
        This API is used to query the data table name list by page.
        """
        
        kwargs = {}
        kwargs["action"] = "ListTableNames"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListTableNamesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListTables(
            self,
            request: models.ListTablesRequest,
            opts: Dict = None,
    ) -> models.ListTablesResponse:
        """
        This API is used to get the table list.
        """
        
        kwargs = {}
        kwargs["action"] = "ListTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListTags(
            self,
            request: models.ListTagsRequest,
            opts: Dict = None,
    ) -> models.ListTagsResponse:
        """
        This API is used to query the tag list. It supports filtering by conditions and includes pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "ListTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListViewNames(
            self,
            request: models.ListViewNamesRequest,
            opts: Dict = None,
    ) -> models.ListViewNamesResponse:
        """
        This API is used to query the list of view names with pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "ListViewNames"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListViewNamesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListViews(
            self,
            request: models.ListViewsRequest,
            opts: Dict = None,
    ) -> models.ListViewsResponse:
        """
        This API is used to obtain the view list.
        """
        
        kwargs = {}
        kwargs["action"] = "ListViews"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListViewsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListVolumes(
            self,
            request: models.ListVolumesRequest,
            opts: Dict = None,
    ) -> models.ListVolumesResponse:
        """
        This API is used to obtain volume information with pagination.
        """
        
        kwargs = {}
        kwargs["action"] = "ListVolumes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListVolumesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkflowRuns(
            self,
            request: models.ListWorkflowRunsRequest,
            opts: Dict = None,
    ) -> models.ListWorkflowRunsResponse:
        """
        This API is used to list workflow runs.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkflowRuns"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkflowRunsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkflowTaskRuns(
            self,
            request: models.ListWorkflowTaskRunsRequest,
            opts: Dict = None,
    ) -> models.ListWorkflowTaskRunsResponse:
        """
        Query the historical operation list of workflow tasks
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkflowTaskRuns"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkflowTaskRunsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkflows(
            self,
            request: models.ListWorkflowsRequest,
            opts: Dict = None,
    ) -> models.ListWorkflowsResponse:
        """
        This API is used to query the list of workflows.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkflows"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkflowsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkspaceGroupUsers(
            self,
            request: models.ListWorkspaceGroupUsersRequest,
            opts: Dict = None,
    ) -> models.ListWorkspaceGroupUsersResponse:
        """
        This API is used to query the list of users in a workspace user group.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkspaceGroupUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkspaceGroupUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkspaceGroups(
            self,
            request: models.ListWorkspaceGroupsRequest,
            opts: Dict = None,
    ) -> models.ListWorkspaceGroupsResponse:
        """
        This API is used to query the list of user groups in a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkspaceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkspaceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkspaceRoles(
            self,
            request: models.ListWorkspaceRolesRequest,
            opts: Dict = None,
    ) -> models.ListWorkspaceRolesResponse:
        """
        This API is used to query the list of workspace roles.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkspaceRoles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkspaceRolesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkspaceUsers(
            self,
            request: models.ListWorkspaceUsersRequest,
            opts: Dict = None,
    ) -> models.ListWorkspaceUsersResponse:
        """
        Queries the list of users in a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkspaceUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkspaceUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ListWorkspaces(
            self,
            request: models.ListWorkspacesRequest,
            opts: Dict = None,
    ) -> models.ListWorkspacesResponse:
        """
        This API is used to query the workspace list. This is a console-level API and can only be called in the central region: for the China site, pass in `ap-guangzhou`; for the international site, pass in `ap-singapore`. Calling this API in other regions will return `UnsupportedRegion`.
        """
        
        kwargs = {}
        kwargs["action"] = "ListWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ListWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PublishQuery(
            self,
            request: models.PublishQueryRequest,
            opts: Dict = None,
    ) -> models.PublishQueryResponse:
        """
        This API is used to publish a SQL script.
        """
        
        kwargs = {}
        kwargs["action"] = "PublishQuery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PublishQueryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveConsoleUsers(
            self,
            request: models.RemoveConsoleUsersRequest,
            opts: Dict = None,
    ) -> models.RemoveConsoleUsersResponse:
        """
        <p>This API is used to remove console users in batches (up to 10 at a time; if any precheck fails, the entire request is rejected; during execution, a single failure does not interrupt subsequent deletions, and the final result is determined by SuccessUins/FailItems). This is a console-level API and can only be called in the central region: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. Calling it in other regions returns UnsupportedRegion.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveConsoleUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveConsoleUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveWorkspaceGroups(
            self,
            request: models.RemoveWorkspaceGroupsRequest,
            opts: Dict = None,
    ) -> models.RemoveWorkspaceGroupsResponse:
        """
        Remove a user group from a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveWorkspaceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveWorkspaceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveWorkspaceUsers(
            self,
            request: models.RemoveWorkspaceUsersRequest,
            opts: Dict = None,
    ) -> models.RemoveWorkspaceUsersResponse:
        """
        <p>This API is used to remove workspace users in batches (up to 10 at a time). The failure of a single UIN does not affect the removal of other UINs. The success or failure is determined by SuccessUins/FailItems.</p>
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveWorkspaceUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveWorkspaceUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RerunWorkflowRun(
            self,
            request: models.RerunWorkflowRunRequest,
            opts: Dict = None,
    ) -> models.RerunWorkflowRunResponse:
        """
        Rerun a workflow
        """
        
        kwargs = {}
        kwargs["action"] = "RerunWorkflowRun"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RerunWorkflowRunResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RevokeEntityPermission(
            self,
            request: models.RevokeEntityPermissionRequest,
            opts: Dict = None,
    ) -> models.RevokeEntityPermissionResponse:
        """
        This API is used to revoke entity operation permissions in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "RevokeEntityPermission"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RevokeEntityPermissionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RunWorkflow(
            self,
            request: models.RunWorkflowRequest,
            opts: Dict = None,
    ) -> models.RunWorkflowResponse:
        """
        Runs the workflow
        """
        
        kwargs = {}
        kwargs["action"] = "RunWorkflow"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RunWorkflowResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SearchAsset(
            self,
            request: models.SearchAssetRequest,
            opts: Dict = None,
    ) -> models.SearchAssetResponse:
        """
        This API is used to perform unified asset search.
        """
        
        kwargs = {}
        kwargs["action"] = "SearchAsset"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SearchAssetResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartCompute(
            self,
            request: models.StartComputeRequest,
            opts: Dict = None,
    ) -> models.StartComputeResponse:
        """
        This API is used to start a compute resource.
        """
        
        kwargs = {}
        kwargs["action"] = "StartCompute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartComputeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopCompute(
            self,
            request: models.StopComputeRequest,
            opts: Dict = None,
    ) -> models.StopComputeResponse:
        """
        This API is used to stop a compute resource.
        """
        
        kwargs = {}
        kwargs["action"] = "StopCompute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopComputeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindWorkflowBundle(
            self,
            request: models.UnbindWorkflowBundleRequest,
            opts: Dict = None,
    ) -> models.UnbindWorkflowBundleResponse:
        """
        Unbind workflow Bundle info
        Description: This interface is semantically equivalent to Detach in the standard verb list. The name Unbind is retained for compatibility with existing product forms.
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindWorkflowBundle"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindWorkflowBundleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateAnalysisSpace(
            self,
            request: models.UpdateAnalysisSpaceRequest,
            opts: Dict = None,
    ) -> models.UpdateAnalysisSpaceResponse:
        """
        This API is used to update the basic information of an analysis space, including its name, description, and sample questions. If Name and Description are not passed in, they remain unchanged. ExampleQuestions is a required field and overwrites the existing value. To update resource binding, call UpdateAnalysisSpaceResources.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateAnalysisSpace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateAnalysisSpaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateCatalog(
            self,
            request: models.UpdateCatalogRequest,
            opts: Dict = None,
    ) -> models.UpdateCatalogResponse:
        """
        This API is used to modify data catalog information.
        Use case: Modify the comment of a data catalog. Pass the `NewComment` field as needed.
        Prerequisite: The data catalog must exist.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateCatalog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateCatalogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateConsoleGroup(
            self,
            request: models.UpdateConsoleGroupRequest,
            opts: Dict = None,
    ) -> models.UpdateConsoleGroupResponse:
        """
        This API is used to modify a console user group. This is a console-level API and can only be called in the central region: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateConsoleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateConsoleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateConsoleUsers(
            self,
            request: models.UpdateConsoleUsersRequest,
            opts: Dict = None,
    ) -> models.UpdateConsoleUsersResponse:
        """
        This API is used to modify a console user role. This is a console-level API and can only be called in the central region: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateConsoleUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateConsoleUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateEntityPermission(
            self,
            request: models.UpdateEntityPermissionRequest,
            opts: Dict = None,
    ) -> models.UpdateEntityPermissionResponse:
        """
        This API is used to update entity operation permissions in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateEntityPermission"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateEntityPermissionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateFile(
            self,
            request: models.UpdateFileRequest,
            opts: Dict = None,
    ) -> models.UpdateFileResponse:
        """
        Update file contents and running configuration (computational resource, default catalog/schema, parameters), and return the file metadata after the update.

        **Prerequisite**
        1. The file corresponding to FileId must exist and be in active status;
        2. The caller has write permission on the file;
        3. To update only the configuration, do not pass in Storage. To update only the content, do not pass in FileConfig.
        4. If FileConfig.ResourceId is not empty, the match between the resource type and file type will be validated.

        **Error codes (Module: `Studio`)**

        | Error Code (Code) | InnerCode | Description | Handling Suggestions |
        | --- | --- | --- | --- |
        | `MissingParameter.WorkspaceId` | 1030001 | lack of WorkspaceId | Please input WorkspaceId |
        | `MissingParameter.FileId` | 1030003 | lack of FileId | Please import FileId |
        | `InvalidParameterValue.FileType` | 1030102 | FileType value not supported | FileType takes FILE/NOTEBOOK_FILE/SQL_FILE |
        | `InvalidParameterValue.ResourceId` | 1030104 | Compute resource type and file type mismatch | Select a computational resource for Python/Notebook and a data analysis resource for SQL |
        | `ResourceNotFound.FileNotFound` | 1030203 | File does not exist or has been deleted | confirm the FileId or call GetFile to check the file status |
        | `UnauthorizedOperation.FileWriteDenied` | 1030302 | No write permission for this file | Contact the file owner or space admin for authorization |
        | `FailedOperation.FileStorageUpdateFailed` | 1030401 | Failed to write file content to storage | Try again later. If the failure persists, contact support with the RequestId. |
        | `InternalError` | 1030900 | Internal service error | Please carry the RequestId and contact support |
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateFolder(
            self,
            request: models.UpdateFolderRequest,
            opts: Dict = None,
    ) -> models.UpdateFolderResponse:
        """
        Update folder (supports rename and move)
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateFolder"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateFolderResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateLocation(
            self,
            request: models.UpdateLocationRequest,
            opts: Dict = None,
    ) -> models.UpdateLocationResponse:
        """
        Modify the storage location
        Use case: Modify the name, description, or attribute information of a storage location
        Prerequisite: The storage location name must exist
        Error code: MetaLakeNotFound - The storage location does not exist.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateLocation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateLocationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateModelVersion(
            self,
            request: models.UpdateModelVersionRequest,
            opts: Dict = None,
    ) -> models.UpdateModelVersionResponse:
        """
        This API is used to modify model version information.
        Use case: Modify the alias or comment of a model version. Pass the corresponding fields as needed.
        Prerequisite: The model version must exist.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateModelVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateModelVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateQuery(
            self,
            request: models.UpdateQueryRequest,
            opts: Dict = None,
    ) -> models.UpdateQueryResponse:
        """
        This API is used to update a SQL script.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateQuery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateQueryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateScheduledTask(
            self,
            request: models.UpdateScheduledTaskRequest,
            opts: Dict = None,
    ) -> models.UpdateScheduledTaskResponse:
        """
        This API is used to update a scheduled task (PATCH semantics; only fields that need to be updated are passed in). If SkillIds/ModelId changes, the sandbox Runtime is rebuilt at the next execution. If MCPIds changes, only the prompt soft guidance is refreshed, and the Runtime is not rebuilt. For tri-state fields (SkillIds and MCPIds): if not passed in, the original values are retained; if an empty string is passed in, the values are cleared; if a non-empty value is passed in, the values are overwritten.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateScheduledTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateScheduledTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateSchema(
            self,
            request: models.UpdateSchemaRequest,
            opts: Dict = None,
    ) -> models.UpdateSchemaResponse:
        """
        This API is used to modify schema information.
        Use case: This API is used to modify the comment of a schema. Pass in the NewComment field as needed.
        Prerequisite: The schema must exist.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateSchema"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateSchemaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateTable(
            self,
            request: models.UpdateTableRequest,
            opts: Dict = None,
    ) -> models.UpdateTableResponse:
        """
        This API is used to modify table information.
        Use case: Modify the name or comment of a table by passing in the NewName/NewComment fields as needed.
        Prerequisite: The table must exist.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateTable"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateTableResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateTableColumn(
            self,
            request: models.UpdateTableColumnRequest,
            opts: Dict = None,
    ) -> models.UpdateTableColumnResponse:
        """
        This API is used to modify the description of a table field.
        Use case: Modify the comments of one or more fields in a table.
        Prerequisites: The user must have write permission on the target table. The field names must exist in the target table.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateTableColumn"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateTableColumnResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateTags(
            self,
            request: models.UpdateTagsRequest,
            opts: Dict = None,
    ) -> models.UpdateTagsResponse:
        """
        This API is used to modify the basic information and values of a tag.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkflow(
            self,
            request: models.UpdateWorkflowRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkflowResponse:
        """
        Updating a Workflow
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkflow"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkflowResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkspace(
            self,
            request: models.UpdateWorkspaceRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkspaceResponse:
        """
        This API is used to modify a workspace. This is a console-level API and can only be called in central regions: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkspace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkspaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkspaceGroupsRoles(
            self,
            request: models.UpdateWorkspaceGroupsRolesRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkspaceGroupsRolesResponse:
        """
        This API is used to update the role of a user group in a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkspaceGroupsRoles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkspaceGroupsRolesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkspaceGroupsTags(
            self,
            request: models.UpdateWorkspaceGroupsTagsRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkspaceGroupsTagsResponse:
        """
        This API is used to modify the user group tag of a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkspaceGroupsTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkspaceGroupsTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkspaceRole(
            self,
            request: models.UpdateWorkspaceRoleRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkspaceRoleResponse:
        """
        Updates a workspace role
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkspaceRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkspaceRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkspaceUsersRoles(
            self,
            request: models.UpdateWorkspaceUsersRolesRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkspaceUsersRolesResponse:
        """
        This API is used to modify the role of a user in a workspace.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkspaceUsersRoles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkspaceUsersRolesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateWorkspaceUsersTags(
            self,
            request: models.UpdateWorkspaceUsersTagsRequest,
            opts: Dict = None,
    ) -> models.UpdateWorkspaceUsersTagsResponse:
        """
        This API is used to modify the user tag of a workspace.
        This API performs a full overwrite modification: each call replaces all directly bound tags of the specified user with the Tags in the request, rather than appending incrementally.
        1. If Tags (including TagId/TagValueId) are passed in: replace with this batch of tags
        2. If Tags is not passed in or an empty array is passed in ("Tags": []): all directly bound tags of all users in UserUins will be cleared. This operation is irreversible, so call it with caution.
        3. Multiple users will share the same batch of Tags. To modify only a single user, pass only that user in UserUins.
        4. Only tags directly bound to users (Source=1) are cleared. Tags inherited from user groups (Source=2) are not affected.
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateWorkspaceUsersTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateWorkspaceUsersTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)