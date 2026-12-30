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
from tencentcloud.makers.v20261113 import models
from typing import Dict


class MakersClient(AbstractClient):
    _apiVersion = '2026-11-13'
    _endpoint = 'makers.intl.tencentcloudapi.com'
    _service = 'makers'

    async def BindDatabase(
            self,
            request: models.BindDatabaseRequest,
            opts: Dict = None,
    ) -> models.BindDatabaseResponse:
        """
        This API is used to bind a READY database to a project in the same site. On the next deployment, {Alias}_URL, {Alias}_PUBLISHABLE_KEY, and {Alias}_SECRET_KEY are injected by alias. The default alias is MY_PG.
        """
        
        kwargs = {}
        kwargs["action"] = "BindDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindKVNamespaceToProject(
            self,
            request: models.BindKVNamespaceToProjectRequest,
            opts: Dict = None,
    ) -> models.BindKVNamespaceToProjectResponse:
        """
        This API is used to bind a new KV namespace under the current account and site to a live project at the same site by variable name. Old KV namespaces are not accepted. No business fields are returned on success.
        """
        
        kwargs = {}
        kwargs["action"] = "BindKVNamespaceToProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindKVNamespaceToProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BlockProject(
            self,
            request: models.BlockProjectRequest,
            opts: Dict = None,
    ) -> models.BlockProjectResponse:
        """
        This API is used to ban or unban projects and domains under the specified site of the current account. Status supports Ban or Normal.
        """
        
        kwargs = {}
        kwargs["action"] = "BlockProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BlockProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelDeployment(
            self,
            request: models.CancelDeploymentRequest,
            opts: Dict = None,
    ) -> models.CancelDeploymentResponse:
        """
        This API is used to cancel a deployment in the `Pending` or `Process` state.
        """
        
        kwargs = {}
        kwargs["action"] = "CancelDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDatabase(
            self,
            request: models.CreateDatabaseRequest,
            opts: Dict = None,
    ) -> models.CreateDatabaseResponse:
        """
        This API is used to create a platform-managed PostgreSQL instance. It is completed synchronously, and Status is READY on success. Use DatabaseRegion instead of the common parameter Region for the database region. You can optionally bind it to a project after it is ready.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDeployment(
            self,
            request: models.CreateDeploymentRequest,
            opts: Dict = None,
    ) -> models.CreateDeploymentResponse:
        """
        This API is used to create a deployment. When uploading artifacts, pass `Upload` for `ViaMeta` and `Provider`, and pass the path of the uploaded object for `TempBucketPath`.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEnvironment(
            self,
            request: models.CreateEnvironmentRequest,
            opts: Dict = None,
    ) -> models.CreateEnvironmentResponse:
        """
        This API is used to create a custom environment (Custom type) for a project. You can specify the environment Slug, associated Git branch, auto-deployment switch, and environment-specific environment variables. The number of custom environments is limited by the site plan, and the free plan does not support them. Branch rules cannot overlap with those of other environments in the project.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEnvironment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEnvironmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEventSubscriptions(
            self,
            request: models.CreateEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.CreateEventSubscriptionsResponse:
        """
        This API is used to create an event subscription at a site. When events such as project deployment, project changes, and domain changes occur, notifications are pushed according to the notification method. Only one subscription can be created for each notification method at each site. For the Webhook method, you need to provide a push URL. When pushing, the WebhookToken is used by the receiver to verify the source. If it is not specified, it is automatically generated.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateKVNamespace(
            self,
            request: models.CreateKVNamespaceRequest,
            opts: Dict = None,
    ) -> models.CreateKVNamespaceResponse:
        """
        This API is used to create a new KV namespace in an explicitly specified site and return its `NamespaceId`. `NamespaceId` cannot be passed in during creation.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateKVNamespace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateKVNamespaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateProject(
            self,
            request: models.CreateProjectRequest,
            opts: Dict = None,
    ) -> models.CreateProjectResponse:
        """
        This API is used to create a project. When uploading artifacts, pass `Upload` for `Provider` and `Custom` for `Channel`.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTenantToken(
            self,
            request: models.CreateTenantTokenRequest,
            opts: Dict = None,
    ) -> models.CreateTenantTokenResponse:
        """
        This API is used to issue a sub API Token for a tenant (Type is tenant). A sub Token can only access projects with the same TenantId. A tenant can have only one sub Token. Issuing it again renews it based on the new Expired value and returns the same Token. You can delete it by TenantId using the DeleteTokens API.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTenantToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTenantTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateZoneCustomDomain(
            self,
            request: models.CreateZoneCustomDomainRequest,
            opts: Dict = None,
    ) -> models.CreateZoneCustomDomainResponse:
        """
        This API is used to bind a custom domain to a specified environment of a project.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateZoneCustomDomain"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateZoneCustomDomainResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDatabase(
            self,
            request: models.DeleteDatabaseRequest,
            opts: Dict = None,
    ) -> models.DeleteDatabaseResponse:
        """
        This API is used to delete a platform-managed PostgreSQL database. If the database is already in the DELETED state, the deletion succeeds directly. If it is in the MIGRATING state, the deletion is rejected.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEnvironment(
            self,
            request: models.DeleteEnvironmentRequest,
            opts: Dict = None,
    ) -> models.DeleteEnvironmentResponse:
        """
        This API is used to delete a custom environment of a project. Built-in environments (Production and Preview) cannot be deleted. After deletion, the deployment records under this environment are moved to the Preview environment. Environment variables that apply only to this environment are deleted, and for variables shared by multiple environments, only the scope of this environment is removed.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEnvironment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEnvironmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEventSubscriptions(
            self,
            request: models.DeleteEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.DeleteEventSubscriptionsResponse:
        """
        This API is used to delete event subscriptions under a site in batches. A maximum of 100 subscriptions can be deleted at a time, and duplicate IDs are automatically deduplicated. If any subscription does not exist or does not belong to the site, the entire batch is not deleted and an error is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteKVNamespace(
            self,
            request: models.DeleteKVNamespaceRequest,
            opts: Dict = None,
    ) -> models.DeleteKVNamespaceResponse:
        """
        This API is used to delete a new KV namespace that is no longer bound to any project in a specified site. If the namespace is still bound to any project, `ResourceInUse.KVNamespaceBound` is returned, and all bindings must be removed first. The `Force` parameter is not supported, and cascading unbinding is not performed. If the namespace does not exist, an error is returned instead of treating the deletion as successful. No business fields are returned upon success.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteKVNamespace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteKVNamespaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteKVRecord(
            self,
            request: models.DeleteKVRecordRequest,
            opts: Dict = None,
    ) -> models.DeleteKVRecordResponse:
        """
        This API is used to delete a single record by its full key name. No business fields are returned upon success. If the key is confirmed not to exist, the operation is also considered successful. However, if the namespace does not exist, you do not have the required permissions, or a service error occurs, the operation is not considered successful.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteKVRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteKVRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeletePlatformMiddleware(
            self,
            request: models.DeletePlatformMiddlewareRequest,
            opts: Dict = None,
    ) -> models.DeletePlatformMiddlewareResponse:
        """
        This API is used to delete platform request middleware.
        """
        
        kwargs = {}
        kwargs["action"] = "DeletePlatformMiddleware"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeletePlatformMiddlewareResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProject(
            self,
            request: models.DeleteProjectRequest,
            opts: Dict = None,
    ) -> models.DeleteProjectResponse:
        """
        This API is used to delete a project. In-progress builds prevent the deletion.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProjectCustomDomains(
            self,
            request: models.DeleteProjectCustomDomainsRequest,
            opts: Dict = None,
    ) -> models.DeleteProjectCustomDomainsResponse:
        """
        This API is used to unbind a custom domain from a project by domain.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProjectCustomDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProjectCustomDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProjectEnvs(
            self,
            request: models.DeleteProjectEnvsRequest,
            opts: Dict = None,
    ) -> models.DeleteProjectEnvsResponse:
        """
        This API is used to delete environment variables by EnvVars. Matching is performed by Id or Key. Value is required but not used for matching, and any value can be passed.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProjectEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProjectEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTokens(
            self,
            request: models.DeleteTokensRequest,
            opts: Dict = None,
    ) -> models.DeleteTokensResponse:
        """
        This API is used to delete an API token by TokenId, or revoke all sub-tokens under a tenant by TenantId. At least one of TokenIds and TenantId must be passed. If no matching token is found, FailedOperation is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTokens"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTokensResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentMetricsByZone(
            self,
            request: models.DescribeAgentMetricsByZoneRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentMetricsByZoneResponse:
        """
        This API is used to query site-level KPI overviews, time series charts, and project-based paginated details for Agent calls, model calls, error rates, average latency, and Token consumption.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentMetricsByZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentMetricsByZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBlobStats(
            self,
            request: models.DescribeBlobStatsRequest,
            opts: Dict = None,
    ) -> models.DescribeBlobStatsResponse:
        """
        This API is used to query the read/write request counts, upstream/downstream traffic time series, and storage capacity snapshot curves of blobs under a site or a specified project.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBlobStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBlobStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudFunctionMetrics(
            self,
            request: models.DescribeCloudFunctionMetricsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudFunctionMetricsResponse:
        """
        This API is used to query the time series data of cloud function or Agent invocations, execution duration, memory usage, resource usage, status code distribution, error rate, and Top paths.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudFunctionMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudFunctionMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudFunctionProjectRequestCount(
            self,
            request: models.DescribeCloudFunctionProjectRequestCountRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudFunctionProjectRequestCountResponse:
        """
        This API is used to query the total number of cloud function or Agent requests for each project under a site within a specified time range, and return up to 1,000 projects in descending order by request count.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudFunctionProjectRequestCount"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudFunctionProjectRequestCountResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCosTempToken(
            self,
            request: models.DescribeCosTempTokenRequest,
            opts: Dict = None,
    ) -> models.DescribeCosTempTokenResponse:
        """
        This API is used to obtain the COS bucket, region, target path, and temporary credentials for uploading artifacts.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCosTempToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCosTempTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseBindings(
            self,
            request: models.DescribeDatabaseBindingsRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseBindingsResponse:
        """
        This API is used to list the projects bound to a library in descending order by binding time.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseBindings"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseBindingsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseDetail(
            self,
            request: models.DescribeDatabaseDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseDetailResponse:
        """
        This API is used to query a single platform-managed PostgreSQL. If it does not exist or does not belong to the current account, InvalidParameter is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseObjects(
            self,
            request: models.DescribeDatabaseObjectsRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseObjectsResponse:
        """
        This API is used to list tables and views under `public`. The database must be `READY`.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseObjects"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseObjectsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseQuota(
            self,
            request: models.DescribeDatabaseQuotaRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseQuotaResponse:
        """
        This API is used to query the account database quota. Used counts undeleted databases by AppId. Limit is determined by the input parameter Plan, and defaults to plan-free.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabases(
            self,
            request: models.DescribeDatabasesRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabasesResponse:
        """
        This API is used to list the databases that are not deleted under the specified AppId, in descending order by creation time. If PageSize is not specified, all databases are returned.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeploymentLog(
            self,
            request: models.DescribeDeploymentLogRequest,
            opts: Dict = None,
    ) -> models.DescribeDeploymentLogResponse:
        """
        This API is used to return the access URL of build logs.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeploymentLog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeploymentLogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeployments(
            self,
            request: models.DescribeDeploymentsRequest,
            opts: Dict = None,
    ) -> models.DescribeDeploymentsResponse:
        """
        This API is used to query the deployment records of a project.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeployments"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeploymentsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEnvironments(
            self,
            request: models.DescribeEnvironmentsRequest,
            opts: Dict = None,
    ) -> models.DescribeEnvironmentsResponse:
        """
        This API is used to query environments in a project, including the built-in Production and Preview environments and custom environments.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEnvironments"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEnvironmentsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEventSubscriptions(
            self,
            request: models.DescribeEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.DescribeEventSubscriptionsResponse:
        """
        This API is used to paginate event subscriptions under a site. It supports filtering by project, event type, notification method, and enablement status, and returns results in ascending order by subscription ID.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVBindings(
            self,
            request: models.DescribeKVBindingsRequest,
            opts: Dict = None,
    ) -> models.DescribeKVBindingsResponse:
        """
        This API is used to query the new KV project bindings of the current account in a specified site. If all filter conditions are omitted, all new KV bindings of the site are listed. If both NamespaceId and ProjectId are passed in, the intersection is returned. When querying by ProjectId, project validation may return ResourceNotFound.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVBindings"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVBindingsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVKeys(
            self,
            request: models.DescribeKVKeysRequest,
            opts: Dict = None,
    ) -> models.DescribeKVKeysResponse:
        """
        This API is used to list key names by page in a specified namespace, with optional prefix filtering. It does not return values. Stop paging when NextCursor is an empty string.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVKeys"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVKeysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVNamespaces(
            self,
            request: models.DescribeKVNamespacesRequest,
            opts: Dict = None,
    ) -> models.DescribeKVNamespacesResponse:
        """
        This API is used to query the new KV namespaces of the current account under a specified site. If all filters are omitted, all new KV namespaces under the site are listed. If both NamespaceId and Name are specified, the intersection is returned. Name must be an exact match, and LIKE fuzzy matching is not supported.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVNamespaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVNamespacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVRecord(
            self,
            request: models.DescribeKVRecordRequest,
            opts: Dict = None,
    ) -> models.DescribeKVRecordResponse:
        """
        This API is used to read a single record by its full key name. Found=false and Value=null are returned only when the key is confirmed not to exist. A lack of permissions, a nonexistent namespace, or a service error is not considered a missing key.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddleware(
            self,
            request: models.DescribePlatformMiddlewareRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareResponse:
        """
        This API is used to query platform request middleware.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddleware"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddlewareEnvs(
            self,
            request: models.DescribePlatformMiddlewareEnvsRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareEnvsResponse:
        """
        This API is used to query the list of environment variables of the platform request middleware in a specified workspace (site), in reverse chronological order by creation time. For encrypted variables, the Value is always returned as an empty string. Environment variables are injected into the env of fetch(request, env, ctx), with a maximum of 64 variables.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddlewareEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddlewareKvBinds(
            self,
            request: models.DescribePlatformMiddlewareKvBindsRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareKvBindsResponse:
        """
        This API is used to query the KV namespace binding list of the platform request middleware in a specified workspace (site). The bound variable names are injected into the runtime as global variables with the js_binding prefix for middleware scripts to call KV methods. The NamespaceId is the OeKvNsId used in other KV APIs.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddlewareKvBinds"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareKvBindsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddlewareToken(
            self,
            request: models.DescribePlatformMiddlewareTokenRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareTokenResponse:
        """
        This API is used to query the upload Token for platform middleware.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddlewareToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjectDatabases(
            self,
            request: models.DescribeProjectDatabasesRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectDatabasesResponse:
        """
        This API is used to list the libraries bound to a project in descending order by binding time. Deleted libraries are not displayed.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjectDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjectEnvs(
            self,
            request: models.DescribeProjectEnvsRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectEnvsResponse:
        """
        This API is used to query project environment variables. If `Env` is not passed in, variables in all scopes are returned.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjectEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjects(
            self,
            request: models.DescribeProjectsRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectsResponse:
        """
        This API is used to query projects under a site by page. Offset is the page offset, and the backend skips Offset * Limit items.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjects"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTimingFunctionAnalysisData(
            self,
            request: models.DescribeTimingFunctionAnalysisDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTimingFunctionAnalysisDataResponse:
        """
        This API is used to query the execution count, CPU time, wall-clock time, and percentile time series data of edge functions under a site or project.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTimingFunctionAnalysisData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTimingFunctionAnalysisDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTimingFunctionRequestCountData(
            self,
            request: models.DescribeTimingFunctionRequestCountDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTimingFunctionRequestCountDataResponse:
        """
        This API is used to query the three time series curves of total requests, successful executions, and abnormal executions of edge functions under a site or project.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTimingFunctionRequestCountData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTimingFunctionRequestCountDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTimingL7StatusCategoryData(
            self,
            request: models.DescribeTimingL7StatusCategoryDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTimingL7StatusCategoryDataResponse:
        """
        This API is used to query the time series curves of L7 status code request counts for the five categories 1XX, 2XX, 3XX, 4XX, and 5XX under a site or a specified project.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTimingL7StatusCategoryData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTimingL7StatusCategoryDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZoneCustomDomains(
            self,
            request: models.DescribeZoneCustomDomainsRequest,
            opts: Dict = None,
    ) -> models.DescribeZoneCustomDomainsResponse:
        """
        This API is used to query the custom domain names and preset domain names of a project under a site.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZoneCustomDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZoneCustomDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZoneL7AnalysisData(
            self,
            request: models.DescribeZoneL7AnalysisDataRequest,
            opts: Dict = None,
    ) -> models.DescribeZoneL7AnalysisDataResponse:
        """
        This API is used to query Makers site-level L7 access time series data (traffic, requests, and bandwidth). The usage of wildcard domains and non-wildcard domains is automatically merged in the backend.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZoneL7AnalysisData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZoneL7AnalysisDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExecuteDatabaseStatement(
            self,
            request: models.ExecuteDatabaseStatementRequest,
            opts: Dict = None,
    ) -> models.ExecuteDatabaseStatementResponse:
        """
        This API is used to perform PostgreSQL database management operations through the customer's own admin account.
        """
        
        kwargs = {}
        kwargs["action"] = "ExecuteDatabaseStatement"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExecuteDatabaseStatementResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDatabaseBinding(
            self,
            request: models.ModifyDatabaseBindingRequest,
            opts: Dict = None,
    ) -> models.ModifyDatabaseBindingResponse:
        """
        This API is used to modify the alias of an existing binding. If the alias remains unchanged, the operation succeeds directly. If the binding does not exist, `ResourceNotFound` is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDatabaseBinding"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDatabaseBindingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDomainHttpConfig(
            self,
            request: models.ModifyDomainHttpConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyDomainHttpConfigResponse:
        """
        This API is used to modify the HTTP configuration of a domain name, including IPv6, HTTP/2, OCSP stapling, forced HTTPS redirect, and HSTS. Configuration items that are not passed in remain unchanged.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDomainHttpConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDomainHttpConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEnvironment(
            self,
            request: models.ModifyEnvironmentRequest,
            opts: Dict = None,
    ) -> models.ModifyEnvironmentResponse:
        """
        This API is used to modify the name, associated branch, auto-deployment switch, or environment-specific environment variables of a project environment. The environment is located by `ProjectId` + `Slug`, and `Slug` cannot be modified. The names of built-in environments (`Production` and `Preview`) cannot be modified. `Production` is always automatically deployed, and `AutoDeploy` does not take effect for it. When `EnvVars` is passed in, all environment variables visible in this environment are replaced.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEnvironment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEnvironmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEventSubscriptions(
            self,
            request: models.ModifyEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.ModifyEventSubscriptionsResponse:
        """
        This API is used to modify the project scope, event types, push URL, authentication Token, or enablement status of an existing event subscription under a site. The subscription is located by SubscriptionId, and the notification method cannot be modified. Fields that are not passed in remain unchanged. If ProjectIds or EventTypes are passed in, they are replaced as a whole. At least one modifiable field must be passed in.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPlatformMiddleware(
            self,
            request: models.ModifyPlatformMiddlewareRequest,
            opts: Dict = None,
    ) -> models.ModifyPlatformMiddlewareResponse:
        """
        This API is used to modify platform request middleware.
        This API cannot be used to directly upload files or code content. The correct steps are as follows:

        1. Use DescribePlatformMiddlewareToken to query the Tencent Cloud COS temporary key.
        2. Use the temporary key obtained in step 1 to upload the middleware content to the platform COS bucket.
        3. Call this API and pass in the SourceKey and FileName returned by DescribePlatformMiddlewareToken.

        Otherwise, this API reports an error.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPlatformMiddleware"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPlatformMiddlewareResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPlatformMiddlewareEnvs(
            self,
            request: models.ModifyPlatformMiddlewareEnvsRequest,
            opts: Dict = None,
    ) -> models.ModifyPlatformMiddlewareEnvsResponse:
        """
        This API is used to fully overwrite the environment variables of the platform request middleware for the site based on the complete target list, with a maximum of 64 items. Variables that are not passed in will be deleted. After a successful save, if the middleware has been published, the original text will be re-read from COS and the js_mod will be recompiled and delivered, without refreshing the wildcard domain. On success, the same Envs structure as the query API is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPlatformMiddlewareEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPlatformMiddlewareEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPlatformMiddlewareKvBinds(
            self,
            request: models.ModifyPlatformMiddlewareKvBindsRequest,
            opts: Dict = None,
    ) -> models.ModifyPlatformMiddlewareKvBindsResponse:
        """
        This API is used to fully overwrite the KV bindings of the platform request middleware for the site based on the complete target list, and refresh all platform wildcard domains of the site. Pass an empty array to clear all bindings. A namespace can be bound only once in the same site, and variable names cannot be duplicated.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPlatformMiddlewareKvBinds"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPlatformMiddlewareKvBindsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProject(
            self,
            request: models.ModifyProjectRequest,
            opts: Dict = None,
    ) -> models.ModifyProjectResponse:
        """
        This API is used to modify the project name and build configuration. Fields that are not passed retain their original values.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProjectEnvs(
            self,
            request: models.ModifyProjectEnvsRequest,
            opts: Dict = None,
    ) -> models.ModifyProjectEnvsResponse:
        """
        This API is used to write environment variables based on the passed-in `EnvVars`.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProjectEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProjectEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyZoneCustomDomainEnv(
            self,
            request: models.ModifyZoneCustomDomainEnvRequest,
            opts: Dict = None,
    ) -> models.ModifyZoneCustomDomainEnvResponse:
        """
        This API is used to switch a bound custom domain to another environment.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyZoneCustomDomainEnv"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyZoneCustomDomainEnvResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PutKVRecord(
            self,
            request: models.PutKVRecordRequest,
            opts: Dict = None,
    ) -> models.PutKVRecordResponse:
        """
        This API is used to write a single text record. If the key already exists, its value is overwritten. Setting an expiration time is not supported. Storage capacity limits only block writes. If the write operation quota is also reached, LimitExceeded.CreateKvStorageQuotaExceeded is returned first. No business fields are returned on success.
        """
        
        kwargs = {}
        kwargs["action"] = "PutKVRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PutKVRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RevealDatabaseCredential(
            self,
            request: models.RevealDatabaseCredentialRequest,
            opts: Dict = None,
    ) -> models.RevealDatabaseCredentialResponse:
        """
        This API is used to deliver the pk_, sk_, and URL of the Data API. The database must be READY. Scope only accepts authenticator. The database password is not returned.
        """
        
        kwargs = {}
        kwargs["action"] = "RevealDatabaseCredential"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RevealDatabaseCredentialResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RevertDeployment(
            self,
            request: models.RevertDeploymentRequest,
            opts: Dict = None,
    ) -> models.RevertDeploymentResponse:
        """
        This API is used to switch the production environment to a specified historical deployment. The preset domain and the Production custom domain point to it, and it is set as the current production version. You can only switch to a deployment whose Env is Production and Status is Success. Otherwise, ResourceNotFound is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "RevertDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RevertDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RotateDatabaseCredential(
            self,
            request: models.RotateDatabaseCredentialRequest,
            opts: Dict = None,
    ) -> models.RotateDatabaseCredentialResponse:
        """
        This API is used to update the key information `PUBLISHABLE_KEY` and `SECRET_KEY`. The old keys become invalid immediately after the update. The project needs to be redeployed to use the new keys, and access will be interrupted during the process.
        """
        
        kwargs = {}
        kwargs["action"] = "RotateDatabaseCredential"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RotateDatabaseCredentialResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindDatabase(
            self,
            request: models.UnbindDatabaseRequest,
            opts: Dict = None,
    ) -> models.UnbindDatabaseResponse:
        """
        This API is used to delete a binding between a database and a project. It does not delete the database or the project. If the binding does not exist, ResourceNotFound is returned.
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindKVNamespaceFromProject(
            self,
            request: models.UnbindKVNamespaceFromProjectRequest,
            opts: Dict = None,
    ) -> models.UnbindKVNamespaceFromProjectResponse:
        """
        This API is used to unbind a new KV namespace from a project under a specified site. If both are still valid, repeated unbinding succeeds even if the binding no longer exists. Project validation may return ResourceNotFound. Unbinding only modifies the management plane configuration and does not revoke access rights of deployed versions in real time. The change takes effect only after the original deployment is redeployed or the related configuration is refreshed. No business fields are returned on success.
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindKVNamespaceFromProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindKVNamespaceFromProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)