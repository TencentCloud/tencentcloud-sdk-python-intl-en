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
from tencentcloud.makers.v20261113 import models


class MakersClient(AbstractClient):
    _apiVersion = '2026-11-13'
    _endpoint = 'makers.intl.tencentcloudapi.com'
    _service = 'makers'


    def BindDatabase(self, request):
        r"""This API is used to bind a READY database to a project in the same site. In the next deployment, {Alias}_URL, {Alias}_PUBLISHABLE_KEY, and {Alias}_SECRET_KEY are injected by alias. The default alias is MY_PG.

        :param request: Request instance for BindDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.BindDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.BindDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.BindDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def BindKVNamespaceToProject(self, request):
        r"""This API is used to bind the new KV namespaces under the current account and site to live projects in the same site by variable name. Old KV namespaces are not accepted. No business fields are returned upon success.

        :param request: Request instance for BindKVNamespaceToProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.BindKVNamespaceToProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.BindKVNamespaceToProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindKVNamespaceToProject", params, headers=headers)
            response = json.loads(body)
            model = models.BindKVNamespaceToProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def BlockProject(self, request):
        r"""This API is used to ban or unban projects and domains under the specified site of the current account. Status supports Ban or Normal.

        :param request: Request instance for BlockProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.BlockProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.BlockProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BlockProject", params, headers=headers)
            response = json.loads(body)
            model = models.BlockProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CancelDeployment(self, request):
        r"""This API is used to cancel a deployment in the Pending or Process state.

        :param request: Request instance for CancelDeployment.
        :type request: :class:`tencentcloud.makers.v20261113.models.CancelDeploymentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CancelDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CancelDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.CancelDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDatabase(self, request):
        r"""This API is used to create a platform-managed PostgreSQL database. It is synchronous, and Status is READY when successful. Use DatabaseRegion for the database region instead of the common Region parameter. You can optionally bind it to a project after it is ready.

        :param request: Request instance for CreateDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDeployment(self, request):
        r"""This API is used to create a deployment. When uploading an artifact, pass Upload for ViaMeta and Provider, and pass the path of the uploaded object for TempBucketPath.

        :param request: Request instance for CreateDeployment.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateDeploymentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEnvironment(self, request):
        r"""This API is used to create a custom environment (`Custom` type) for a project. You can specify the environment identifier `Slug`, the associated Git branch, the auto-deployment switch, and environment-specific environment variables. The number of custom environments is limited by the site plan, and the free plan does not support them. Branch rules cannot overlap with those of other environments in the project.

        :param request: Request instance for CreateEnvironment.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateEnvironmentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateEnvironmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEnvironment", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEnvironmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEventSubscriptions(self, request):
        r"""This API is used to create an event subscription under a site. Notifications are pushed through the specified notification method when events such as project deployment, project changes, and domain changes occur. Only one subscription can be created for each notification method per site. For the Webhook method, a push URL is required. During push, the WebhookToken is used by the receiver to verify the source, and it is automatically generated if not specified.

        :param request: Request instance for CreateEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateKVNamespace(self, request):
        r"""This API is used to create a new KV namespace in an explicitly specified site and return its NamespaceId. NamespaceId cannot be passed in during creation.

        :param request: Request instance for CreateKVNamespace.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateKVNamespaceRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateKVNamespaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateKVNamespace", params, headers=headers)
            response = json.loads(body)
            model = models.CreateKVNamespaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateProject(self, request):
        r"""This API is used to create a project. When uploading artifacts, pass `Upload` for `Provider` and `Custom` for `Channel`.

        :param request: Request instance for CreateProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateProject", params, headers=headers)
            response = json.loads(body)
            model = models.CreateProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTenantToken(self, request):
        r"""This API is used to issue a sub-API token for a tenant (Type is tenant). A sub-token can only access projects with the same TenantId. A tenant can have only one sub-token. Issuing it again renews the same token with the new Expired value and returns the same token. You can delete it by TenantId using the DeleteTokens API.

        :param request: Request instance for CreateTenantToken.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateTenantTokenRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateTenantTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTenantToken", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTenantTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateZoneCustomDomain(self, request):
        r"""Bind a custom domain name to a specified environment of a project.

        :param request: Request instance for CreateZoneCustomDomain.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateZoneCustomDomainRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateZoneCustomDomainResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateZoneCustomDomain", params, headers=headers)
            response = json.loads(body)
            model = models.CreateZoneCustomDomainResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDatabase(self, request):
        r"""This API is used to delete a platform-managed PostgreSQL database. If the database is already in the DELETED state, the API returns success directly. If the database is in the MIGRATING state, the API rejects the request.

        :param request: Request instance for DeleteDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEnvironment(self, request):
        r"""This API is used to delete a custom environment of a project. Built-in environments (`Production` and `Preview`) cannot be deleted. After deletion, the deployment records under the environment are moved to the `Preview` environment. Environment variables that apply only to the environment are deleted, and for variables shared by multiple environments, only the scope of the environment is removed.

        :param request: Request instance for DeleteEnvironment.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteEnvironmentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteEnvironmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEnvironment", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEnvironmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEventSubscriptions(self, request):
        r"""This API is used to delete event subscriptions under a site in batches, with a maximum of 100 per request. Duplicate IDs are automatically deduplicated. If any subscription does not exist or does not belong to the site, the entire batch is not deleted and an error is returned.

        :param request: Request instance for DeleteEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteKVNamespace(self, request):
        r"""This API is used to delete a new KV namespace that is not bound to any project in the specified site. If the namespace is still bound to any project, `ResourceInUse.KVNamespaceBound` is returned, and all bindings must be removed first. The `Force` parameter is not supported, and cascading unbinding is not performed. If the namespace does not exist, an error is returned instead of treating the deletion as successful. No business fields are returned upon success.

        :param request: Request instance for DeleteKVNamespace.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteKVNamespaceRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteKVNamespaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteKVNamespace", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteKVNamespaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteKVRecord(self, request):
        r"""This API is used to delete a single record by its full key name. No business fields are returned upon success. If the key is confirmed to not exist, the deletion is also considered successful. If the namespace does not exist, you do not have the required permissions, or a service error occurs, the deletion is not considered successful.

        :param request: Request instance for DeleteKVRecord.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteKVRecordRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteKVRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteKVRecord", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteKVRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePlatformMiddleware(self, request):
        r"""This API is used to delete the platform request middleware.

        :param request: Request instance for DeletePlatformMiddleware.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeletePlatformMiddlewareRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeletePlatformMiddlewareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePlatformMiddleware", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePlatformMiddlewareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProject(self, request):
        r"""Delete a project. In-progress builds prevent deletion.

        :param request: Request instance for DeleteProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProject", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProjectCustomDomains(self, request):
        r"""Unbind a custom domain name from a project by domain name.

        :param request: Request instance for DeleteProjectCustomDomains.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteProjectCustomDomainsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteProjectCustomDomainsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProjectCustomDomains", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProjectCustomDomainsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProjectEnvs(self, request):
        r"""Delete environment variables by EnvVars. Match by Id or Key. Value is required but not used for matching. You can pass any value.

        :param request: Request instance for DeleteProjectEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteProjectEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteProjectEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProjectEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProjectEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTokens(self, request):
        r"""This API is used to delete an API token by TokenId, or invalidate all sub-tokens under a tenant by TenantId. At least one of TokenIds and TenantId must be passed. If no matching token is found, FailedOperation is returned.

        :param request: Request instance for DeleteTokens.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteTokensRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteTokensResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTokens", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTokensResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentMetricsByZone(self, request):
        r"""This API is used to query site-level Agent invocations, model invocations, error rate, average latency, Token consumption KPI overview, time series charts, and paginated details by project.

        :param request: Request instance for DescribeAgentMetricsByZone.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeAgentMetricsByZoneRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeAgentMetricsByZoneResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentMetricsByZone", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentMetricsByZoneResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBlobStats(self, request):
        r"""This API is used to query the read/write request count, upstream/downstream traffic time series, and storage capacity snapshot curves of Blobs under a site or a specified project.

        :param request: Request instance for DescribeBlobStats.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeBlobStatsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeBlobStatsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBlobStats", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBlobStatsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCloudFunctionMetrics(self, request):
        r"""This API is used to query the invocation count, execution duration, memory usage, resource usage, status code distribution, error rate, and Top path time series data of cloud functions or agents.

        :param request: Request instance for DescribeCloudFunctionMetrics.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionMetricsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCloudFunctionMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCloudFunctionMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCloudFunctionProjectRequestCount(self, request):
        r"""This API is used to query the total number of cloud function or Agent requests for each project under a site within a specified time range, and return up to 1,000 projects in descending order by request count.

        :param request: Request instance for DescribeCloudFunctionProjectRequestCount.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionProjectRequestCountRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionProjectRequestCountResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCloudFunctionProjectRequestCount", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCloudFunctionProjectRequestCountResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCosTempToken(self, request):
        r"""Get the COS bucket, region, target path, and temporary key for uploading artifacts.

        :param request: Request instance for DescribeCosTempToken.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeCosTempTokenRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeCosTempTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCosTempToken", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCosTempTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseBindings(self, request):
        r"""This API is used to list the projects bound to a database in descending order by binding time.

        :param request: Request instance for DescribeDatabaseBindings.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseBindingsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseBindingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseBindings", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseBindingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseDetail(self, request):
        r"""This API is used to query a single platform-managed PostgreSQL. If it does not exist or does not belong to the current account, InvalidParameter is returned.

        :param request: Request instance for DescribeDatabaseDetail.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseDetailRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseObjects(self, request):
        r"""This API is used to list tables and views under the public schema. The database must be in the READY state.

        :param request: Request instance for DescribeDatabaseObjects.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseObjectsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseObjectsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseObjects", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseObjectsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseQuota(self, request):
        r"""This API is used to query the account database quota. Used counts the undeleted databases by AppId. Limit is determined by the input parameter Plan, and defaults to plan-free.

        :param request: Request instance for DescribeDatabaseQuota.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseQuotaRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseQuotaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseQuota", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseQuotaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabases(self, request):
        r"""This API is used to list the undeleted databases under the specified AppId in descending order by creation time. If PageSize is not specified, all databases are returned.

        :param request: Request instance for DescribeDatabases.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabasesRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabasesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabases", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabasesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeploymentLog(self, request):
        r"""Return the access address of the build log.

        :param request: Request instance for DescribeDeploymentLog.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentLogRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentLogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeploymentLog", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeploymentLogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeployments(self, request):
        r"""Query deployment records of a project.

        :param request: Request instance for DescribeDeployments.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeployments", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeploymentsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEnvironments(self, request):
        r"""Query environments in a project, including built-in Production, Preview, and custom environments.

        :param request: Request instance for DescribeEnvironments.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeEnvironmentsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeEnvironmentsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEnvironments", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEnvironmentsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEventSubscriptions(self, request):
        r"""This API is used to query event subscriptions under a site with pagination. It supports filtering by project, event type, notification method, and enablement status, and returns results in ascending order by subscription ID.

        :param request: Request instance for DescribeEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVBindings(self, request):
        r"""This API is used to query the new KV project bindings of the current account in the specified site. If all filter conditions are omitted, all new KV bindings in the site are listed. If both `NamespaceId` and `ProjectId` are specified, the intersection is returned. When querying by `ProjectId`, project validation may return `ResourceNotFound`.

        :param request: Request instance for DescribeKVBindings.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVBindingsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVBindingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVBindings", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVBindingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVKeys(self, request):
        r"""This API is used to list key names by page in a specified namespace, with optional prefix filtering. Values are not returned. Stop paging when `NextCursor` is an empty string.

        :param request: Request instance for DescribeKVKeys.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVKeysRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVKeysResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVKeys", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVKeysResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVNamespaces(self, request):
        r"""This API is used to query the new KV namespaces of the current account in the specified site. If all filter conditions are omitted, all new KV namespaces in the site are listed. If both NamespaceId and Name are specified, the intersection is returned. Name is matched exactly, and fuzzy matching with LIKE is not supported.

        :param request: Request instance for DescribeKVNamespaces.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVNamespacesRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVNamespacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVNamespaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVNamespacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVRecord(self, request):
        r"""This API is used to read a single record by its full key name. Found=false and Value=null are returned only when the key is confirmed to not exist. Lack of permissions, a nonexistent namespace, or a service error are not considered as a missing key.

        :param request: Request instance for DescribeKVRecord.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVRecordRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVRecord", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformMiddleware(self, request):
        r"""This API is used to query the platform request middleware.

        :param request: Request instance for DescribePlatformMiddleware.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformMiddleware", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformMiddlewareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformMiddlewareToken(self, request):
        r"""This API is used to query the upload Token of the platform middleware.

        :param request: Request instance for DescribePlatformMiddlewareToken.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareTokenRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformMiddlewareToken", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformMiddlewareTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProjectDatabases(self, request):
        r"""This API is used to list the databases bound to a project in descending order by binding time. Deleted databases are not displayed.

        :param request: Request instance for DescribeProjectDatabases.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeProjectDatabasesRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeProjectDatabasesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProjectDatabases", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProjectDatabasesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProjectEnvs(self, request):
        r"""Query project environment variables. If Env is not specified, return all application scopes.

        :param request: Request instance for DescribeProjectEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeProjectEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeProjectEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProjectEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProjectEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProjects(self, request):
        r"""This API is used to query projects under a site by page. Offset is the page number offset, and the backend skips Offset * Limit items.

        :param request: Request instance for DescribeProjects.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeProjectsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeProjectsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProjects", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProjectsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTimingFunctionAnalysisData(self, request):
        r"""This API is used to query the execution count, CPU time, wall-clock time, and quantile time series data of edge functions under a site or project.

        :param request: Request instance for DescribeTimingFunctionAnalysisData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionAnalysisDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionAnalysisDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTimingFunctionAnalysisData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTimingFunctionAnalysisDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTimingFunctionRequestCountData(self, request):
        r"""This API is used to query the three time series curves of total requests, successful executions, and abnormal executions of edge functions under a site or project.

        :param request: Request instance for DescribeTimingFunctionRequestCountData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionRequestCountDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionRequestCountDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTimingFunctionRequestCountData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTimingFunctionRequestCountDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTimingL7StatusCategoryData(self, request):
        r"""This API is used to query the time series curves of L7 status code request counts for the five categories 1XX, 2XX, 3XX, 4XX, and 5XX under a site or a specified project.

        :param request: Request instance for DescribeTimingL7StatusCategoryData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeTimingL7StatusCategoryDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeTimingL7StatusCategoryDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTimingL7StatusCategoryData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTimingL7StatusCategoryDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeZoneCustomDomains(self, request):
        r"""Queries the custom and preset domain names of a project under a site.

        :param request: Request instance for DescribeZoneCustomDomains.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeZoneCustomDomainsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeZoneCustomDomainsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeZoneCustomDomains", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeZoneCustomDomainsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeZoneL7AnalysisData(self, request):
        r"""This API is used to query site-level L7 access time series data (traffic, number of requests, and bandwidth) for Makers. Usage of wildcard domains and non-wildcard domains is automatically merged in the backend.

        :param request: Request instance for DescribeZoneL7AnalysisData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeZoneL7AnalysisDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeZoneL7AnalysisDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeZoneL7AnalysisData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeZoneL7AnalysisDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExecuteDatabaseStatement(self, request):
        r"""This API is used to perform PostgreSQL database management operations through the customer's own admin account.

        :param request: Request instance for ExecuteDatabaseStatement.
        :type request: :class:`tencentcloud.makers.v20261113.models.ExecuteDatabaseStatementRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ExecuteDatabaseStatementResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExecuteDatabaseStatement", params, headers=headers)
            response = json.loads(body)
            model = models.ExecuteDatabaseStatementResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDatabaseBinding(self, request):
        r"""This API is used to modify the alias of an existing binding. If the alias remains unchanged, the operation succeeds directly. If the binding does not exist, ResourceNotFound is returned.

        :param request: Request instance for ModifyDatabaseBinding.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyDatabaseBindingRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyDatabaseBindingResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDatabaseBinding", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDatabaseBindingResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEnvironment(self, request):
        r"""This API is used to modify the name, associated branch, auto-deployment switch, or environment-specific environment variables of a project environment. The environment is located by `ProjectId` + `Slug`, and `Slug` cannot be modified. The name of built-in environments (`Production` and `Preview`) cannot be modified. `Production` is always auto-deployed, and `AutoDeploy` does not take effect for it. When `EnvVars` is passed in, all environment variables visible under the environment are replaced.

        :param request: Request instance for ModifyEnvironment.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyEnvironmentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyEnvironmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEnvironment", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEnvironmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEventSubscriptions(self, request):
        r"""This API is used to modify the project scope, event types, push URL, authentication Token, or enablement status of an existing event subscription under a site. The subscription is located by `SubscriptionId`, and the notification method cannot be modified. Fields that are not passed in remain unchanged. If `ProjectIds` or `EventTypes` is passed in, it is replaced as a whole. At least one modifiable field must be passed in.

        :param request: Request instance for ModifyEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPlatformMiddleware(self, request):
        r"""This API is used to modify the platform request middleware.
        This API cannot be used to directly upload files or code content. The correct steps are as follows:

        1. First, use DescribePlatformMiddlewareToken to query the Tencent Cloud COS temporary secret key.
        2. Use the temporary secret key obtained in step 1 to upload the middleware content to the platform COS bucket.
        3. Call this API and pass in the SourceKey and FileName returned by DescribePlatformMiddlewareToken.

        Otherwise, this API reports an error.

        :param request: Request instance for ModifyPlatformMiddleware.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPlatformMiddleware", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPlatformMiddlewareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyProject(self, request):
        r"""This API is used to modify the project name and build configuration. Fields that are not passed retain their original values.

        :param request: Request instance for ModifyProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyProject", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyProjectEnvs(self, request):
        r"""Write environment variables based on the passed-in EnvVars.

        :param request: Request instance for ModifyProjectEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyProjectEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyProjectEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyProjectEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyProjectEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyZoneCustomDomainEnv(self, request):
        r"""Switch a bound custom domain name to another environment.

        :param request: Request instance for ModifyZoneCustomDomainEnv.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyZoneCustomDomainEnvRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyZoneCustomDomainEnvResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyZoneCustomDomainEnv", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyZoneCustomDomainEnvResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PutKVRecord(self, request):
        r"""This API is used to write a single text record. If the key already exists, its value is overwritten. Setting an expiration time is not supported. Storage capacity limits only prevent writes. If the write operation quota is also reached, LimitExceeded.CreateKvStorageQuotaExceeded is returned first. No business fields are returned upon success.

        :param request: Request instance for PutKVRecord.
        :type request: :class:`tencentcloud.makers.v20261113.models.PutKVRecordRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.PutKVRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PutKVRecord", params, headers=headers)
            response = json.loads(body)
            model = models.PutKVRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RevealDatabaseCredential(self, request):
        r"""This API is used to deliver the pk_, sk_, and address of the Data API. The database must be READY. Scope only accepts authenticator. The database password is not returned.

        :param request: Request instance for RevealDatabaseCredential.
        :type request: :class:`tencentcloud.makers.v20261113.models.RevealDatabaseCredentialRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.RevealDatabaseCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RevealDatabaseCredential", params, headers=headers)
            response = json.loads(body)
            model = models.RevealDatabaseCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RevertDeployment(self, request):
        r"""This API is used to switch the production environment to a specified historical deployment. The default domain and the Production custom domain point to it, and it is set as the current production version. You can only switch to a deployment whose Env is Production and Status is Success. Otherwise, ResourceNotFound is returned.

        :param request: Request instance for RevertDeployment.
        :type request: :class:`tencentcloud.makers.v20261113.models.RevertDeploymentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.RevertDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RevertDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.RevertDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RotateDatabaseCredential(self, request):
        r"""This API is used to update the key information PUBLISHABLE_KEY and SECRET_KEY. The old keys become invalid immediately after the update. The project needs to be redeployed to use the new keys, and access will be interrupted during the process.

        :param request: Request instance for RotateDatabaseCredential.
        :type request: :class:`tencentcloud.makers.v20261113.models.RotateDatabaseCredentialRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.RotateDatabaseCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RotateDatabaseCredential", params, headers=headers)
            response = json.loads(body)
            model = models.RotateDatabaseCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindDatabase(self, request):
        r"""This API is used to delete a binding between a database and a project. It does not delete the database or the project. If the binding does not exist, ResourceNotFound is returned.

        :param request: Request instance for UnbindDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.UnbindDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.UnbindDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindKVNamespaceFromProject(self, request):
        r"""This API is used to unbind a new KV namespace from a project in the specified site. If both the namespace and the project are still valid, repeated unbinding succeeds even if the binding no longer exists. Project validation may return `ResourceNotFound`. Unbinding only modifies the management plane configuration and does not revoke access rights of deployed versions in real time. The change takes effect only after the original deployment is redeployed or the related configuration is refreshed. No business fields are returned upon success.

        :param request: Request instance for UnbindKVNamespaceFromProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.UnbindKVNamespaceFromProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.UnbindKVNamespaceFromProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindKVNamespaceFromProject", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindKVNamespaceFromProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))