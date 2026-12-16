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

import json

from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException
from tencentcloud.common.abstract_client import AbstractClient
from tencentcloud.databuddy.v20260715 import models


class DatabuddyClient(AbstractClient):
    _apiVersion = '2026-07-15'
    _endpoint = 'databuddy.intl.tencentcloudapi.com'
    _service = 'databuddy'


    def AddConsoleUsers(self, request):
        r"""This API is used to add a console user. It is a console-level API and can only be called in the central region: pass in ap-guangzhou for the China site and ap-singapore for the international site. If it is called in other regions, UnsupportedRegion will be returned.

        :param request: Request instance for AddConsoleUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.AddConsoleUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.AddConsoleUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("AddConsoleUsers", params, headers=headers)
            response = json.loads(body)
            model = models.AddConsoleUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def AddWorkspaceGroups(self, request):
        r"""This API is used to add a workspace user group.

        :param request: Request instance for AddWorkspaceGroups.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.AddWorkspaceGroupsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.AddWorkspaceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("AddWorkspaceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.AddWorkspaceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def AddWorkspaceUsers(self, request):
        r"""This API is used to create user groups.

        :param request: Request instance for AddWorkspaceUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.AddWorkspaceUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.AddWorkspaceUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("AddWorkspaceUsers", params, headers=headers)
            response = json.loads(body)
            model = models.AddWorkspaceUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def BatchAttachAssetTag(self, request):
        r"""This API is used to tag multiple assets in batches, process them independently by asset dimension, and support simultaneous updates of asset-level tags and field-level tags.

        :param request: Request instance for BatchAttachAssetTag.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.BatchAttachAssetTagRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.BatchAttachAssetTagResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BatchAttachAssetTag", params, headers=headers)
            response = json.loads(body)
            model = models.BatchAttachAssetTagResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAnalysisSpace(self, request):
        r"""This API is used to create an analysis space and bind four types of resources: TABLE, SEMANTIC_MODEL, ENTITY, and LOGICAL_VIEW. The backend validates the format of ResourceId and the validity of upstream resources by resource type. If the creation succeeds, AnalysisSpaceId is returned.

        :param request: Request instance for CreateAnalysisSpace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateAnalysisSpaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateAnalysisSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAnalysisSpace", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAnalysisSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateCatalog(self, request):
        r"""This API is used to create a data catalog.

        :param request: Request instance for CreateCatalog.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateCatalogRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateCatalogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateCatalog", params, headers=headers)
            response = json.loads(body)
            model = models.CreateCatalogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateConsoleGroup(self, request):
        r"""This API is used to create a console user group. This is a console-level API and can only be called in central regions: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.

        :param request: Request instance for CreateConsoleGroup.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateConsoleGroupRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateConsoleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateConsoleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateConsoleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateExperiment(self, request):
        r"""This API is used to create an experiment. An experiment is a container for MLflow training tracking, used to hold training run records and logged models. It supports five types: MACHINE_LEARNING/CLASSIFICATION/REGRESSION/FORECASTING/AGENT. For AutoML types (classification/regression/time-series forecasting), AutoMlConf and TrainingData must also be passed in.

        :param request: Request instance for CreateExperiment.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateExperimentRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateExperimentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateExperiment", params, headers=headers)
            response = json.loads(body)
            model = models.CreateExperimentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateFile(self, request):
        r"""This API is used to create a file (Notebook, SQL, Python, etc.) in the workspace file tree of Studio (unified development IDE). After successful creation, the complete metadata of the file is returned.

        **Prerequisites**
        1. The workspace corresponding to `WorkspaceId` exists, and the caller is a member of the workspace;
        2. The parent folder corresponding to `ParentFolderPath` must exist, and the caller must have write permission on it (pass `/` for the root directory);
        3. `FileName` must be unique within the same parent folder (including the file extension);
        4. The extension of `FileName` must match `FileType` (`.ipynb` ↔ `NOTEBOOK_FILE`, `.sql` ↔ `SQL_FILE`);
        5. To create a file with content, pass the content through `Storage` (for large files, use COS transfer; for small files, put the content in `Storage.Content`).

        :param request: Request instance for CreateFile.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateFileRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateFile", params, headers=headers)
            response = json.loads(body)
            model = models.CreateFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateFolder(self, request):
        r"""Create a folder

        :param request: Request instance for CreateFolder.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateFolderRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateFolderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateFolder", params, headers=headers)
            response = json.loads(body)
            model = models.CreateFolderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateLocation(self, request):
        r"""This API is used to create a storage location.
        Use case: This API is used to create a new storage location in a data lake warehouse.

        :param request: Request instance for CreateLocation.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateLocationRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateLocationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateLocation", params, headers=headers)
            response = json.loads(body)
            model = models.CreateLocationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateModel(self, request):
        r"""This API is used to create a model.

        :param request: Request instance for CreateModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateModel", params, headers=headers)
            response = json.loads(body)
            model = models.CreateModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateModelVersion(self, request):
        r"""This API is used to create a model version.

        :param request: Request instance for CreateModelVersion.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateModelVersionRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateModelVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateModelVersion", params, headers=headers)
            response = json.loads(body)
            model = models.CreateModelVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateQuery(self, request):
        r"""This API is used to create a SQL script.

        :param request: Request instance for CreateQuery.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateQueryRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateQueryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateQuery", params, headers=headers)
            response = json.loads(body)
            model = models.CreateQueryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateScheduledTask(self, request):
        r"""This API is used to create a scheduled task.

        :param request: Request instance for CreateScheduledTask.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateScheduledTaskRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSchema(self, request):
        r"""This API is used to create a schema.

        :param request: Request instance for CreateSchema.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateSchemaRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateSchemaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSchema", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSchemaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTags(self, request):
        r"""This API is used to create tags and supports creating tags and their tag values in batches.

        :param request: Request instance for CreateTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTags", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateVolume(self, request):
        r"""This API is used to create a volume.

        :param request: Request instance for CreateVolume.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateVolumeRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateVolumeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateVolume", params, headers=headers)
            response = json.loads(body)
            model = models.CreateVolumeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateWorkflow(self, request):
        r"""This API is used to create a workflow.

        :param request: Request instance for CreateWorkflow.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateWorkflowRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateWorkflowResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWorkflow", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWorkflowResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateWorkspace(self, request):
        r"""This API is used to create a workspace. This is a console-level API and can only be called in central regions: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.

        :param request: Request instance for CreateWorkspace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateWorkspaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateWorkspaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWorkspace", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWorkspaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateWorkspaceRole(self, request):
        r"""Creates a workspace role

        :param request: Request instance for CreateWorkspaceRole.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.CreateWorkspaceRoleRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.CreateWorkspaceRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateWorkspaceRole", params, headers=headers)
            response = json.loads(body)
            model = models.CreateWorkspaceRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAnalysisSpace(self, request):
        r"""This API is used to delete an analysis space (soft delete). AnalysisSpaceId can be obtained through CreateAnalysisSpace, ListAnalysisSpaces, or GetAnalysisSpace.

        :param request: Request instance for DeleteAnalysisSpace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteAnalysisSpaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteAnalysisSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAnalysisSpace", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAnalysisSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteCatalog(self, request):
        r"""This API is used to delete a catalog.

        :param request: Request instance for DeleteCatalog.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteCatalogRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteCatalogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteCatalog", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteCatalogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteCompute(self, request):
        r"""This API is used to delete a compute resource.

        :param request: Request instance for DeleteCompute.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteComputeRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteComputeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteCompute", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteComputeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteConsoleGroups(self, request):
        r"""This API is used to delete a console user group. This is a console-level API and can only be called in the central region: for the China site, pass in `ap-guangzhou`; for the international site, pass in `ap-singapore`. Calling this API in other regions will return `UnsupportedRegion`.

        :param request: Request instance for DeleteConsoleGroups.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteConsoleGroupsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteConsoleGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteConsoleGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteConsoleGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteFile(self, request):
        r"""This API is used to move a file to the recycle bin (soft delete) and clear the version records and execution result snapshots of the file.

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

        :param request: Request instance for DeleteFile.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteFileRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteFile", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteFolder(self, request):
        r"""Delete folder

        :param request: Request instance for DeleteFolder.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteFolderRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteFolderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteFolder", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteFolderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteModel(self, request):
        r"""This API is used to delete a model.

        :param request: Request instance for DeleteModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteModel", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteQuery(self, request):
        r"""This API is used to delete a SQL script.

        :param request: Request instance for DeleteQuery.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteQueryRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteQueryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteQuery", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteQueryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteScheduledTask(self, request):
        r"""This API is used to delete a scheduled task.

        :param request: Request instance for DeleteScheduledTask.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteScheduledTaskRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSchema(self, request):
        r"""This API is used to delete a schema.

        :param request: Request instance for DeleteSchema.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteSchemaRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteSchemaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSchema", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSchemaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSemanticModel(self, request):
        r"""This API is used to delete a semantic entity (in YAML format).

        :param request: Request instance for DeleteSemanticModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteSemanticModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteSemanticModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSemanticModel", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSemanticModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTable(self, request):
        r"""This API is used to delete a table.

        :param request: Request instance for DeleteTable.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteTableRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteTableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTable", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTags(self, request):
        r"""This API is used to delete tags in batches. Governance tags are converted to custom tags instead of being physically deleted.

        :param request: Request instance for DeleteTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTags", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteView(self, request):
        r"""This API is used to delete a view.

        :param request: Request instance for DeleteView.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteViewRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteViewResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteView", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteViewResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteVolume(self, request):
        r"""This API is used to delete a data volume.

        :param request: Request instance for DeleteVolume.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteVolumeRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteVolumeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteVolume", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteVolumeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteWorkflow(self, request):
        r"""Deletes a workflow

        :param request: Request instance for DeleteWorkflow.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteWorkflowRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteWorkflowResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteWorkflow", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteWorkflowResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteWorkspace(self, request):
        r"""Delete a workspace.

        :param request: Request instance for DeleteWorkspace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteWorkspaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteWorkspaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteWorkspace", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteWorkspaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteWorkspaceRole(self, request):
        r"""Delete a workspace role.

        :param request: Request instance for DeleteWorkspaceRole.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DeleteWorkspaceRoleRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DeleteWorkspaceRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteWorkspaceRole", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteWorkspaceRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DisableSemanticModel(self, request):
        r"""This API is used to take a semantic entity offline (in YAML format).

        :param request: Request instance for DisableSemanticModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.DisableSemanticModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.DisableSemanticModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DisableSemanticModel", params, headers=headers)
            response = json.loads(body)
            model = models.DisableSemanticModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def EnableSemanticModel(self, request):
        r"""This API is used to bring a semantic entity online (in YAML format).

        :param request: Request instance for EnableSemanticModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.EnableSemanticModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.EnableSemanticModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("EnableSemanticModel", params, headers=headers)
            response = json.loads(body)
            model = models.EnableSemanticModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExportSemanticModel(self, request):
        r"""This API is used to export semantic assets in YAML format.

        :param request: Request instance for ExportSemanticModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ExportSemanticModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ExportSemanticModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExportSemanticModel", params, headers=headers)
            response = json.loads(body)
            model = models.ExportSemanticModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetAnalysisSpace(self, request):
        r"""This API is used to obtain the details of an analysis space (basic information only, excluding the resource list). To obtain the resource list, call ListAnalysisSpaceResources.

        :param request: Request instance for GetAnalysisSpace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetAnalysisSpaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetAnalysisSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetAnalysisSpace", params, headers=headers)
            response = json.loads(body)
            model = models.GetAnalysisSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetAssetTags(self, request):
        r"""This API is used to query the tag information of assets in batches.

        :param request: Request instance for GetAssetTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetAssetTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetAssetTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetAssetTags", params, headers=headers)
            response = json.loads(body)
            model = models.GetAssetTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetCatalog(self, request):
        r"""This API is used to query catalog details.

        :param request: Request instance for GetCatalog.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetCatalogRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetCatalogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetCatalog", params, headers=headers)
            response = json.loads(body)
            model = models.GetCatalogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetFile(self, request):
        r"""This API is used to obtain file metadata, optionally including file content, and supports reading historical snapshots by version.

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

        :param request: Request instance for GetFile.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetFileRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetFile", params, headers=headers)
            response = json.loads(body)
            model = models.GetFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetFolder(self, request):
        r"""Get folder details.

        :param request: Request instance for GetFolder.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetFolderRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetFolderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetFolder", params, headers=headers)
            response = json.loads(body)
            model = models.GetFolderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetModel(self, request):
        r"""This API is used to obtain model details.

        :param request: Request instance for GetModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetModel", params, headers=headers)
            response = json.loads(body)
            model = models.GetModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetModelVersion(self, request):
        r"""This API is used to obtain model version details.

        :param request: Request instance for GetModelVersion.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetModelVersionRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetModelVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetModelVersion", params, headers=headers)
            response = json.loads(body)
            model = models.GetModelVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetQuery(self, request):
        r"""This API is used to obtain SQL script details.

        :param request: Request instance for GetQuery.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetQueryRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetQueryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetQuery", params, headers=headers)
            response = json.loads(body)
            model = models.GetQueryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetQueryRun(self, request):
        r"""This API is used to obtain the result of an SQL script execution record.

        :param request: Request instance for GetQueryRun.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetQueryRunRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetQueryRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetQueryRun", params, headers=headers)
            response = json.loads(body)
            model = models.GetQueryRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetSchema(self, request):
        r"""This API is used to query schema details.

        :param request: Request instance for GetSchema.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetSchemaRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetSchemaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetSchema", params, headers=headers)
            response = json.loads(body)
            model = models.GetSchemaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetSemanticModel(self, request):
        r"""This API is used to query the details of a semantic model.

        :param request: Request instance for GetSemanticModel.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetSemanticModelRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetSemanticModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetSemanticModel", params, headers=headers)
            response = json.loads(body)
            model = models.GetSemanticModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetTable(self, request):
        r"""This API is used to query table details.

        :param request: Request instance for GetTable.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetTableRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetTableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetTable", params, headers=headers)
            response = json.loads(body)
            model = models.GetTableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetTables(self, request):
        r"""This API is used to obtain table metadata in batches. Use case: obtain detailed metadata of tables in batches based on a list of full table names (catalogName.schemaName.tableName). Prerequisites: read permission on the corresponding workspace is required, and only tables in catalogs for which the current workspace has permissions are returned. Permission check: filter tables by obtaining authorized catalog names through getAuthedCatalogNames. Tables that are not within the permission scope are silently skipped. Limitation: FullNames supports a maximum of 20 full table names.

        :param request: Request instance for GetTables.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetTablesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetTablesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetTables", params, headers=headers)
            response = json.loads(body)
            model = models.GetTablesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetTags(self, request):
        r"""This API is used to query tag names and tag values in batches by tag ID and value ID. The results correspond to the order of the requested QueryItems.

        :param request: Request instance for GetTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetTags", params, headers=headers)
            response = json.loads(body)
            model = models.GetTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetView(self, request):
        r"""This API is used to query view details.

        :param request: Request instance for GetView.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetViewRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetViewResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetView", params, headers=headers)
            response = json.loads(body)
            model = models.GetViewResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetVolume(self, request):
        r"""This API is used to get model details.

        :param request: Request instance for GetVolume.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetVolumeRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetVolumeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetVolume", params, headers=headers)
            response = json.loads(body)
            model = models.GetVolumeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetWorkflow(self, request):
        r"""This API is used to query workflow details.

        :param request: Request instance for GetWorkflow.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetWorkflowRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetWorkflowResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetWorkflow", params, headers=headers)
            response = json.loads(body)
            model = models.GetWorkflowResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetWorkflowRun(self, request):
        r"""Queries workflow running details.

        :param request: Request instance for GetWorkflowRun.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetWorkflowRunRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetWorkflowRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetWorkflowRun", params, headers=headers)
            response = json.loads(body)
            model = models.GetWorkflowRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetWorkflowTaskRun(self, request):
        r"""Query task execution details

        :param request: Request instance for GetWorkflowTaskRun.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetWorkflowTaskRunRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetWorkflowTaskRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetWorkflowTaskRun", params, headers=headers)
            response = json.loads(body)
            model = models.GetWorkflowTaskRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetWorkspace(self, request):
        r"""Queries the details of a workspace.

        :param request: Request instance for GetWorkspace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GetWorkspaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GetWorkspaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetWorkspace", params, headers=headers)
            response = json.loads(body)
            model = models.GetWorkspaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GrantEntityPermission(self, request):
        r"""This API is used to grant operation permissions to entities in batches.

        :param request: Request instance for GrantEntityPermission.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.GrantEntityPermissionRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.GrantEntityPermissionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GrantEntityPermission", params, headers=headers)
            response = json.loads(body)
            model = models.GrantEntityPermissionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def KillWorkflowRun(self, request):
        r"""This API is used to terminate a workflow run.

        :param request: Request instance for KillWorkflowRun.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.KillWorkflowRunRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.KillWorkflowRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("KillWorkflowRun", params, headers=headers)
            response = json.loads(body)
            model = models.KillWorkflowRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListAnalysisSpaces(self, request):
        r"""This API is used to query the list of analysis spaces with page-based pagination. Enterprise sharing: visible to all members in the same workspace of the enterprise. The list is sorted by creation time in descending order.

        :param request: Request instance for ListAnalysisSpaces.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListAnalysisSpacesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListAnalysisSpacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListAnalysisSpaces", params, headers=headers)
            response = json.loads(body)
            model = models.ListAnalysisSpacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListCatalogNames(self, request):
        r"""This API is used to query the data catalog name list by page.

        :param request: Request instance for ListCatalogNames.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListCatalogNamesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListCatalogNamesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListCatalogNames", params, headers=headers)
            response = json.loads(body)
            model = models.ListCatalogNamesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListCatalogs(self, request):
        r"""This API is used to obtain a paginated list of data catalogs.

        :param request: Request instance for ListCatalogs.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListCatalogsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListCatalogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListCatalogs", params, headers=headers)
            response = json.loads(body)
            model = models.ListCatalogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListConsoleGroupUsers(self, request):
        r"""Queries the console user group member list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.

        :param request: Request instance for ListConsoleGroupUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleGroupUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleGroupUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListConsoleGroupUsers", params, headers=headers)
            response = json.loads(body)
            model = models.ListConsoleGroupUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListConsoleGroups(self, request):
        r"""Queries the console user group list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.

        :param request: Request instance for ListConsoleGroups.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleGroupsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListConsoleGroups", params, headers=headers)
            response = json.loads(body)
            model = models.ListConsoleGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListConsoleRoles(self, request):
        r"""Queries the console role list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.

        :param request: Request instance for ListConsoleRoles.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleRolesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleRolesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListConsoleRoles", params, headers=headers)
            response = json.loads(body)
            model = models.ListConsoleRolesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListConsoleUsers(self, request):
        r"""Queries the console user list. This API is a console-level API and is only supported in the central region: use ap-guangzhou for the Chinese site and ap-singapore for the international site. Calls from other regions will return UnsupportedRegion.

        :param request: Request instance for ListConsoleUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListConsoleUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListConsoleUsers", params, headers=headers)
            response = json.loads(body)
            model = models.ListConsoleUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListEntityPermissionScopes(self, request):
        r"""This API is used to query entity permission types.

        :param request: Request instance for ListEntityPermissionScopes.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListEntityPermissionScopesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListEntityPermissionScopesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListEntityPermissionScopes", params, headers=headers)
            response = json.loads(body)
            model = models.ListEntityPermissionScopesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListEntityPermissions(self, request):
        r"""This API is used to query the list of authorized entities.

        :param request: Request instance for ListEntityPermissions.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListEntityPermissionsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListEntityPermissionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListEntityPermissions", params, headers=headers)
            response = json.loads(body)
            model = models.ListEntityPermissionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListEntityTypeMetas(self, request):
        r"""This API is used to query all supported entity types and their display names.

        :param request: Request instance for ListEntityTypeMetas.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListEntityTypeMetasRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListEntityTypeMetasResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListEntityTypeMetas", params, headers=headers)
            response = json.loads(body)
            model = models.ListEntityTypeMetasResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListFeatureTables(self, request):
        r"""This API is used to query the feature table list.

        :param request: Request instance for ListFeatureTables.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListFeatureTablesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListFeatureTablesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListFeatureTables", params, headers=headers)
            response = json.loads(body)
            model = models.ListFeatureTablesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListFiles(self, request):
        r"""Get the folder and file list

        :param request: Request instance for ListFiles.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListFilesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListFilesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListFiles", params, headers=headers)
            response = json.loads(body)
            model = models.ListFilesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListLocations(self, request):
        r"""This API is used to query the storage location list by page.
        Use case: This API is used to query the storage location details list in a data lake warehouse by page, with support for pattern matching and snapshot pagination.

        :param request: Request instance for ListLocations.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListLocationsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListLocationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListLocations", params, headers=headers)
            response = json.loads(body)
            model = models.ListLocationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListModels(self, request):
        r"""This API is used to obtain model information by page.

        :param request: Request instance for ListModels.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListModelsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListModelsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListModels", params, headers=headers)
            response = json.loads(body)
            model = models.ListModelsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListQueries(self, request):
        r"""This API is used to obtain the SQL script list.

        :param request: Request instance for ListQueries.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListQueriesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListQueriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListQueries", params, headers=headers)
            response = json.loads(body)
            model = models.ListQueriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListQueryRuns(self, request):
        r"""This API is used to obtain all running records of a SQL script.

        :param request: Request instance for ListQueryRuns.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListQueryRunsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListQueryRunsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListQueryRuns", params, headers=headers)
            response = json.loads(body)
            model = models.ListQueryRunsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListReleasedQueries(self, request):
        r"""This API is used to obtain the list of published SQL scripts.

        :param request: Request instance for ListReleasedQueries.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListReleasedQueriesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListReleasedQueriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListReleasedQueries", params, headers=headers)
            response = json.loads(body)
            model = models.ListReleasedQueriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListScheduledTaskLogs(self, request):
        r"""This API is used to query the execution record list.

        :param request: Request instance for ListScheduledTaskLogs.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListScheduledTaskLogsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListScheduledTaskLogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListScheduledTaskLogs", params, headers=headers)
            response = json.loads(body)
            model = models.ListScheduledTaskLogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListScheduledTasks(self, request):
        r"""This API is used to query the scheduled task list in a workspace by page. It supports filtering by SessionType, AnalysisSpaceId, and TaskName. The response contains the complete task details, including SkillIds and MCPIds.

        :param request: Request instance for ListScheduledTasks.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListScheduledTasksRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListScheduledTasksResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListScheduledTasks", params, headers=headers)
            response = json.loads(body)
            model = models.ListScheduledTasksResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListSchemaNames(self, request):
        r"""This API is used to query the database name list by page.

        :param request: Request instance for ListSchemaNames.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListSchemaNamesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListSchemaNamesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListSchemaNames", params, headers=headers)
            response = json.loads(body)
            model = models.ListSchemaNamesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListSchemas(self, request):
        r"""This API is used to get the schema list.

        :param request: Request instance for ListSchemas.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListSchemasRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListSchemasResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListSchemas", params, headers=headers)
            response = json.loads(body)
            model = models.ListSchemasResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListSemanticModels(self, request):
        r"""This API is used to query the list of semantic models.

        :param request: Request instance for ListSemanticModels.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListSemanticModelsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListSemanticModelsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListSemanticModels", params, headers=headers)
            response = json.loads(body)
            model = models.ListSemanticModelsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListTableNames(self, request):
        r"""This API is used to query the data table name list by page.

        :param request: Request instance for ListTableNames.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListTableNamesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListTableNamesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListTableNames", params, headers=headers)
            response = json.loads(body)
            model = models.ListTableNamesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListTables(self, request):
        r"""This API is used to get the table list.

        :param request: Request instance for ListTables.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListTablesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListTablesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListTables", params, headers=headers)
            response = json.loads(body)
            model = models.ListTablesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListTags(self, request):
        r"""This API is used to query the tag list. It supports filtering by conditions and includes pagination.

        :param request: Request instance for ListTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListTags", params, headers=headers)
            response = json.loads(body)
            model = models.ListTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListViewNames(self, request):
        r"""This API is used to query the list of view names with pagination.

        :param request: Request instance for ListViewNames.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListViewNamesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListViewNamesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListViewNames", params, headers=headers)
            response = json.loads(body)
            model = models.ListViewNamesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListViews(self, request):
        r"""This API is used to obtain the view list.

        :param request: Request instance for ListViews.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListViewsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListViewsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListViews", params, headers=headers)
            response = json.loads(body)
            model = models.ListViewsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListVolumes(self, request):
        r"""This API is used to obtain volume information with pagination.

        :param request: Request instance for ListVolumes.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListVolumesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListVolumesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListVolumes", params, headers=headers)
            response = json.loads(body)
            model = models.ListVolumesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkflowRuns(self, request):
        r"""This API is used to list workflow runs.

        :param request: Request instance for ListWorkflowRuns.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkflowRunsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkflowRunsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkflowRuns", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkflowRunsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkflowTaskRuns(self, request):
        r"""Query the historical operation list of workflow tasks

        :param request: Request instance for ListWorkflowTaskRuns.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkflowTaskRunsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkflowTaskRunsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkflowTaskRuns", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkflowTaskRunsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkflows(self, request):
        r"""This API is used to query the list of workflows.

        :param request: Request instance for ListWorkflows.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkflowsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkflowsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkflows", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkflowsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkspaceGroupUsers(self, request):
        r"""This API is used to query the list of users in a workspace user group.

        :param request: Request instance for ListWorkspaceGroupUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceGroupUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceGroupUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkspaceGroupUsers", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkspaceGroupUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkspaceGroups(self, request):
        r"""This API is used to query the list of user groups in a workspace.

        :param request: Request instance for ListWorkspaceGroups.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceGroupsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkspaceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkspaceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkspaceRoles(self, request):
        r"""This API is used to query the list of workspace roles.

        :param request: Request instance for ListWorkspaceRoles.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceRolesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceRolesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkspaceRoles", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkspaceRolesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkspaceUsers(self, request):
        r"""Queries the list of users in a workspace.

        :param request: Request instance for ListWorkspaceUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspaceUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkspaceUsers", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkspaceUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ListWorkspaces(self, request):
        r"""This API is used to query the workspace list. This is a console-level API and can only be called in the central region: for the China site, pass in `ap-guangzhou`; for the international site, pass in `ap-singapore`. Calling this API in other regions will return `UnsupportedRegion`.

        :param request: Request instance for ListWorkspaces.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspacesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.ListWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ListWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.ListWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PublishQuery(self, request):
        r"""This API is used to publish a SQL script.

        :param request: Request instance for PublishQuery.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.PublishQueryRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.PublishQueryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PublishQuery", params, headers=headers)
            response = json.loads(body)
            model = models.PublishQueryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RemoveConsoleUsers(self, request):
        r"""<p>This API is used to remove console users in batches (up to 10 at a time; if any precheck fails, the entire request is rejected; during execution, a single failure does not interrupt subsequent deletions, and the final result is determined by SuccessUins/FailItems). This is a console-level API and can only be called in the central region: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. Calling it in other regions returns UnsupportedRegion.</p>

        :param request: Request instance for RemoveConsoleUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.RemoveConsoleUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.RemoveConsoleUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RemoveConsoleUsers", params, headers=headers)
            response = json.loads(body)
            model = models.RemoveConsoleUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RemoveWorkspaceGroups(self, request):
        r"""Remove a user group from a workspace.

        :param request: Request instance for RemoveWorkspaceGroups.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.RemoveWorkspaceGroupsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.RemoveWorkspaceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RemoveWorkspaceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.RemoveWorkspaceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RemoveWorkspaceUsers(self, request):
        r"""<p>This API is used to remove workspace users in batches (up to 10 at a time). The failure of a single UIN does not affect the removal of other UINs. The success or failure is determined by SuccessUins/FailItems.</p>

        :param request: Request instance for RemoveWorkspaceUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.RemoveWorkspaceUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.RemoveWorkspaceUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RemoveWorkspaceUsers", params, headers=headers)
            response = json.loads(body)
            model = models.RemoveWorkspaceUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RerunWorkflowRun(self, request):
        r"""Rerun a workflow

        :param request: Request instance for RerunWorkflowRun.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.RerunWorkflowRunRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.RerunWorkflowRunResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RerunWorkflowRun", params, headers=headers)
            response = json.loads(body)
            model = models.RerunWorkflowRunResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RevokeEntityPermission(self, request):
        r"""This API is used to revoke entity operation permissions in batches.

        :param request: Request instance for RevokeEntityPermission.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.RevokeEntityPermissionRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.RevokeEntityPermissionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RevokeEntityPermission", params, headers=headers)
            response = json.loads(body)
            model = models.RevokeEntityPermissionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RunWorkflow(self, request):
        r"""Runs the workflow

        :param request: Request instance for RunWorkflow.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.RunWorkflowRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.RunWorkflowResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RunWorkflow", params, headers=headers)
            response = json.loads(body)
            model = models.RunWorkflowResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SearchAsset(self, request):
        r"""This API is used to perform unified asset search.

        :param request: Request instance for SearchAsset.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.SearchAssetRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.SearchAssetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SearchAsset", params, headers=headers)
            response = json.loads(body)
            model = models.SearchAssetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StartCompute(self, request):
        r"""This API is used to start a compute resource.

        :param request: Request instance for StartCompute.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.StartComputeRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.StartComputeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StartCompute", params, headers=headers)
            response = json.loads(body)
            model = models.StartComputeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopCompute(self, request):
        r"""This API is used to stop a compute resource.

        :param request: Request instance for StopCompute.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.StopComputeRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.StopComputeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopCompute", params, headers=headers)
            response = json.loads(body)
            model = models.StopComputeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindWorkflowBundle(self, request):
        r"""Unbind workflow Bundle info
        Description: This interface is semantically equivalent to Detach in the standard verb list. The name Unbind is retained for compatibility with existing product forms.

        :param request: Request instance for UnbindWorkflowBundle.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UnbindWorkflowBundleRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UnbindWorkflowBundleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindWorkflowBundle", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindWorkflowBundleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateAnalysisSpace(self, request):
        r"""This API is used to update the basic information of an analysis space, including its name, description, and sample questions. If Name and Description are not passed in, they remain unchanged. ExampleQuestions is a required field and overwrites the existing value. To update resource binding, call UpdateAnalysisSpaceResources.

        :param request: Request instance for UpdateAnalysisSpace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateAnalysisSpaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateAnalysisSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateAnalysisSpace", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateAnalysisSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateCatalog(self, request):
        r"""This API is used to modify data catalog information.
        Use case: Modify the comment of a data catalog. Pass the `NewComment` field as needed.
        Prerequisite: The data catalog must exist.

        :param request: Request instance for UpdateCatalog.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateCatalogRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateCatalogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateCatalog", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateCatalogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateConsoleGroup(self, request):
        r"""This API is used to modify a console user group. This is a console-level API and can only be called in the central region: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.

        :param request: Request instance for UpdateConsoleGroup.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateConsoleGroupRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateConsoleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateConsoleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateConsoleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateConsoleUsers(self, request):
        r"""This API is used to modify a console user role. This is a console-level API and can only be called in the central region: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.

        :param request: Request instance for UpdateConsoleUsers.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateConsoleUsersRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateConsoleUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateConsoleUsers", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateConsoleUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateEntityPermission(self, request):
        r"""This API is used to update entity operation permissions in batches.

        :param request: Request instance for UpdateEntityPermission.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateEntityPermissionRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateEntityPermissionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateEntityPermission", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateEntityPermissionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateFile(self, request):
        r"""Update file contents and running configuration (computational resource, default catalog/schema, parameters), and return the file metadata after the update.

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

        :param request: Request instance for UpdateFile.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateFileRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateFile", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateFolder(self, request):
        r"""Update folder (supports rename and move)

        :param request: Request instance for UpdateFolder.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateFolderRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateFolderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateFolder", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateFolderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateLocation(self, request):
        r"""Modify the storage location
        Use case: Modify the name, description, or attribute information of a storage location
        Prerequisite: The storage location name must exist
        Error code: MetaLakeNotFound - The storage location does not exist.

        :param request: Request instance for UpdateLocation.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateLocationRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateLocationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateLocation", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateLocationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateModelVersion(self, request):
        r"""This API is used to modify model version information.
        Use case: Modify the alias or comment of a model version. Pass the corresponding fields as needed.
        Prerequisite: The model version must exist.

        :param request: Request instance for UpdateModelVersion.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateModelVersionRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateModelVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateModelVersion", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateModelVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateQuery(self, request):
        r"""This API is used to update a SQL script.

        :param request: Request instance for UpdateQuery.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateQueryRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateQueryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateQuery", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateQueryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateScheduledTask(self, request):
        r"""This API is used to update a scheduled task (PATCH semantics; only fields that need to be updated are passed in). If SkillIds/ModelId changes, the sandbox Runtime is rebuilt at the next execution. If MCPIds changes, only the prompt soft guidance is refreshed, and the Runtime is not rebuilt. For tri-state fields (SkillIds and MCPIds): if not passed in, the original values are retained; if an empty string is passed in, the values are cleared; if a non-empty value is passed in, the values are overwritten.

        :param request: Request instance for UpdateScheduledTask.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateScheduledTaskRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateScheduledTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateScheduledTask", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateScheduledTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateSchema(self, request):
        r"""This API is used to modify schema information.
        Use case: This API is used to modify the comment of a schema. Pass in the NewComment field as needed.
        Prerequisite: The schema must exist.

        :param request: Request instance for UpdateSchema.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateSchemaRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateSchemaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateSchema", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateSchemaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateTable(self, request):
        r"""This API is used to modify table information.
        Use case: Modify the name or comment of a table by passing in the NewName/NewComment fields as needed.
        Prerequisite: The table must exist.

        :param request: Request instance for UpdateTable.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateTableRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateTableResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateTable", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateTableResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateTableColumn(self, request):
        r"""This API is used to modify the description of a table field.
        Use case: Modify the comments of one or more fields in a table.
        Prerequisites: The user must have write permission on the target table. The field names must exist in the target table.

        :param request: Request instance for UpdateTableColumn.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateTableColumnRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateTableColumnResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateTableColumn", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateTableColumnResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateTags(self, request):
        r"""This API is used to modify the basic information and values of a tag.

        :param request: Request instance for UpdateTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateTags", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkflow(self, request):
        r"""Updating a Workflow

        :param request: Request instance for UpdateWorkflow.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkflowRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkflowResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkflow", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkflowResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkspace(self, request):
        r"""This API is used to modify a workspace. This is a console-level API and can only be called in central regions: for the China site, pass in ap-guangzhou; for the international site, pass in ap-singapore. If it is called in other regions, UnsupportedRegion will be returned.

        :param request: Request instance for UpdateWorkspace.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkspace", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkspaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkspaceGroupsRoles(self, request):
        r"""This API is used to update the role of a user group in a workspace.

        :param request: Request instance for UpdateWorkspaceGroupsRoles.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceGroupsRolesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceGroupsRolesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkspaceGroupsRoles", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkspaceGroupsRolesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkspaceGroupsTags(self, request):
        r"""This API is used to modify the user group tag of a workspace.

        :param request: Request instance for UpdateWorkspaceGroupsTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceGroupsTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceGroupsTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkspaceGroupsTags", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkspaceGroupsTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkspaceRole(self, request):
        r"""Updates a workspace role

        :param request: Request instance for UpdateWorkspaceRole.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceRoleRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkspaceRole", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkspaceRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkspaceUsersRoles(self, request):
        r"""This API is used to modify the role of a user in a workspace.

        :param request: Request instance for UpdateWorkspaceUsersRoles.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceUsersRolesRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceUsersRolesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkspaceUsersRoles", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkspaceUsersRolesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateWorkspaceUsersTags(self, request):
        r"""This API is used to modify the user tag of a workspace.
        This API performs a full overwrite modification: each call replaces all directly bound tags of the specified user with the Tags in the request, rather than appending incrementally.
        1. If Tags (including TagId/TagValueId) are passed in: replace with this batch of tags
        2. If Tags is not passed in or an empty array is passed in ("Tags": []): all directly bound tags of all users in UserUins will be cleared. This operation is irreversible, so call it with caution.
        3. Multiple users will share the same batch of Tags. To modify only a single user, pass only that user in UserUins.
        4. Only tags directly bound to users (Source=1) are cleared. Tags inherited from user groups (Source=2) are not affected.

        :param request: Request instance for UpdateWorkspaceUsersTags.
        :type request: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceUsersTagsRequest`
        :rtype: :class:`tencentcloud.databuddy.v20260715.models.UpdateWorkspaceUsersTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateWorkspaceUsersTags", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateWorkspaceUsersTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))