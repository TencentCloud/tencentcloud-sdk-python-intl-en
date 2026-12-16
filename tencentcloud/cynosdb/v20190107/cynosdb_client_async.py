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
from tencentcloud.cynosdb.v20190107 import models
from typing import Dict


class CynosdbClient(AbstractClient):
    _apiVersion = '2019-01-07'
    _endpoint = 'cynosdb.intl.tencentcloudapi.com'
    _service = 'cynosdb'

    async def ActivateInstance(
            self,
            request: models.ActivateInstanceRequest,
            opts: Dict = None,
    ) -> models.ActivateInstanceResponse:
        """
        This API is used to restore access to isolated instances.
        """
        
        kwargs = {}
        kwargs["action"] = "ActivateInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ActivateInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ActivateLibraDBCluster(
            self,
            request: models.ActivateLibraDBClusterRequest,
            opts: Dict = None,
    ) -> models.ActivateLibraDBClusterResponse:
        """
        Release the analysis cluster from quarantined state
        """
        
        kwargs = {}
        kwargs["action"] = "ActivateLibraDBCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ActivateLibraDBClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ActivateLibraDBInstance(
            self,
            request: models.ActivateLibraDBInstanceRequest,
            opts: Dict = None,
    ) -> models.ActivateLibraDBInstanceResponse:
        """
        This API is used to unbind an isolated read-only analysis engine instance.
        """
        
        kwargs = {}
        kwargs["action"] = "ActivateLibraDBInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ActivateLibraDBInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddClusterSlaveZone(
            self,
            request: models.AddClusterSlaveZoneRequest,
            opts: Dict = None,
    ) -> models.AddClusterSlaveZoneResponse:
        """
        This API is used to enable multi-AZ deployment for a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "AddClusterSlaveZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddClusterSlaveZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddInstances(
            self,
            request: models.AddInstancesRequest,
            opts: Dict = None,
    ) -> models.AddInstancesResponse:
        """
        This API is used to add instances to a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "AddInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddLibraDBInstances(
            self,
            request: models.AddLibraDBInstancesRequest,
            opts: Dict = None,
    ) -> models.AddLibraDBInstancesResponse:
        """
        This API is used to add read-only analysis engine to a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "AddLibraDBInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddLibraDBInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddServerlessRoInstances(
            self,
            request: models.AddServerlessRoInstancesRequest,
            opts: Dict = None,
    ) -> models.AddServerlessRoInstancesResponse:
        """
        Add a read-only instance to a serverless cluster
        """
        
        kwargs = {}
        kwargs["action"] = "AddServerlessRoInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddServerlessRoInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AssociateSecurityGroups(
            self,
            request: models.AssociateSecurityGroupsRequest,
            opts: Dict = None,
    ) -> models.AssociateSecurityGroupsResponse:
        """
        This API is used to bulk bind security groups to cloud resources.
        """
        
        kwargs = {}
        kwargs["action"] = "AssociateSecurityGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AssociateSecurityGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindClusterResourcePackages(
            self,
            request: models.BindClusterResourcePackagesRequest,
            opts: Dict = None,
    ) -> models.BindClusterResourcePackagesResponse:
        """
        This API is used to bind resource packages to a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "BindClusterResourcePackages"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindClusterResourcePackagesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CalculateBackupSaveSecExpires(
            self,
            request: models.CalculateBackupSaveSecExpiresRequest,
            opts: Dict = None,
    ) -> models.CalculateBackupSaveSecExpiresResponse:
        """
        Calculate the backup file list that will expire and be deleted after the backup retention period is modified.
        """
        
        kwargs = {}
        kwargs["action"] = "CalculateBackupSaveSecExpires"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CalculateBackupSaveSecExpiresResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelTask(
            self,
            request: models.CancelTaskRequest,
            opts: Dict = None,
    ) -> models.CancelTaskResponse:
        """
        Cancel to be executed tasks
        """
        
        kwargs = {}
        kwargs["action"] = "CancelTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCreateLibraDBInstance(
            self,
            request: models.CheckCreateLibraDBInstanceRequest,
            opts: Dict = None,
    ) -> models.CheckCreateLibraDBInstanceResponse:
        """
        This API is used to verify whether it is possible to add a read-only analysis engine instance to the cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCreateLibraDBInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCreateLibraDBInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckTransferClusterZone(
            self,
            request: models.CheckTransferClusterZoneRequest,
            opts: Dict = None,
    ) -> models.CheckTransferClusterZoneResponse:
        """
        This API is used to check whether cross-AZ migration can be initiated.
        """
        
        kwargs = {}
        kwargs["action"] = "CheckTransferClusterZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckTransferClusterZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseAuditService(
            self,
            request: models.CloseAuditServiceRequest,
            opts: Dict = None,
    ) -> models.CloseAuditServiceResponse:
        """
        This API is used to close the database audit service for a TDSQL-C MySQL instance.
        """
        
        kwargs = {}
        kwargs["action"] = "CloseAuditService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseAuditServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseClusterPasswordComplexity(
            self,
            request: models.CloseClusterPasswordComplexityRequest,
            opts: Dict = None,
    ) -> models.CloseClusterPasswordComplexityResponse:
        """
        This API is used to disable password complexity for a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CloseClusterPasswordComplexity"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseClusterPasswordComplexityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseProxy(
            self,
            request: models.CloseProxyRequest,
            opts: Dict = None,
    ) -> models.CloseProxyResponse:
        """
        This API is used to shut down the database proxy service of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CloseProxy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseProxyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseProxyEndPoint(
            self,
            request: models.CloseProxyEndPointRequest,
            opts: Dict = None,
    ) -> models.CloseProxyEndPointResponse:
        """
        This API is used to close the database proxy connection address.
        """
        
        kwargs = {}
        kwargs["action"] = "CloseProxyEndPoint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseProxyEndPointResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseSSL(
            self,
            request: models.CloseSSLRequest,
            opts: Dict = None,
    ) -> models.CloseSSLResponse:
        """
        This API is used to disable SSL encryption.
        """
        
        kwargs = {}
        kwargs["action"] = "CloseSSL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseSSLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseWan(
            self,
            request: models.CloseWanRequest,
            opts: Dict = None,
    ) -> models.CloseWanResponse:
        """
        This API is used to disable public network.
        """
        
        kwargs = {}
        kwargs["action"] = "CloseWan"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseWanResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CopyBackupToVault(
            self,
            request: models.CopyBackupToVaultRequest,
            opts: Dict = None,
    ) -> models.CopyBackupToVaultResponse:
        """
        Copy the backup file to the designated backup safe.
        """
        
        kwargs = {}
        kwargs["action"] = "CopyBackupToVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CopyBackupToVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CopyClusterPasswordComplexity(
            self,
            request: models.CopyClusterPasswordComplexityRequest,
            opts: Dict = None,
    ) -> models.CopyClusterPasswordComplexityResponse:
        """
        This API is used to copy the password complexity of a replication cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CopyClusterPasswordComplexity"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CopyClusterPasswordComplexityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAccounts(
            self,
            request: models.CreateAccountsRequest,
            opts: Dict = None,
    ) -> models.CreateAccountsResponse:
        """
        This API is used to create user accounts.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAuditRuleTemplate(
            self,
            request: models.CreateAuditRuleTemplateRequest,
            opts: Dict = None,
    ) -> models.CreateAuditRuleTemplateResponse:
        """
        This API is used to create an audit rule template.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAuditRuleTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAuditRuleTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBackup(
            self,
            request: models.CreateBackupRequest,
            opts: Dict = None,
    ) -> models.CreateBackupResponse:
        """
        This API is used to create a manual backup for a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBackup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBackupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCLSDelivery(
            self,
            request: models.CreateCLSDeliveryRequest,
            opts: Dict = None,
    ) -> models.CreateCLSDeliveryResponse:
        """
        This API is used to create log delivery.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCLSDelivery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCLSDeliveryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateClusterDatabase(
            self,
            request: models.CreateClusterDatabaseRequest,
            opts: Dict = None,
    ) -> models.CreateClusterDatabaseResponse:
        """
        This API is used to create a database.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateClusterDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateClusterDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateClusters(
            self,
            request: models.CreateClustersRequest,
            opts: Dict = None,
    ) -> models.CreateClustersResponse:
        """
        This API is used to create a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateIntegrateCluster(
            self,
            request: models.CreateIntegrateClusterRequest,
            opts: Dict = None,
    ) -> models.CreateIntegrateClusterResponse:
        """
        This API is used to purchase a new cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateIntegrateCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateIntegrateClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateLibraDBClusterAccounts(
            self,
            request: models.CreateLibraDBClusterAccountsRequest,
            opts: Dict = None,
    ) -> models.CreateLibraDBClusterAccountsResponse:
        """
        This API is used to create an analysis cluster account.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateLibraDBClusterAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateLibraDBClusterAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateLibraDBClusters(
            self,
            request: models.CreateLibraDBClustersRequest,
            opts: Dict = None,
    ) -> models.CreateLibraDBClustersResponse:
        """
        This API is used to create a TDSQL-C analysis cluster
        """
        
        kwargs = {}
        kwargs["action"] = "CreateLibraDBClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateLibraDBClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateParamTemplate(
            self,
            request: models.CreateParamTemplateRequest,
            opts: Dict = None,
    ) -> models.CreateParamTemplateResponse:
        """
        This API is used to create a parameter template.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateParamTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateParamTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateProxy(
            self,
            request: models.CreateProxyRequest,
            opts: Dict = None,
    ) -> models.CreateProxyResponse:
        """
        This API is used to enable the database proxy for a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProxy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProxyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateProxyEndPoint(
            self,
            request: models.CreateProxyEndPointRequest,
            opts: Dict = None,
    ) -> models.CreateProxyEndPointResponse:
        """
        This API is used to create a database proxy connection point.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProxyEndPoint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProxyEndPointResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateProxyEndPoints(
            self,
            request: models.CreateProxyEndPointsRequest,
            opts: Dict = None,
    ) -> models.CreateProxyEndPointsResponse:
        """
        This API is used to create database proxy connection points in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProxyEndPoints"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProxyEndPointsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateResourcePackage(
            self,
            request: models.CreateResourcePackageRequest,
            opts: Dict = None,
    ) -> models.CreateResourcePackageResponse:
        """
        This API is used to create a resource package.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateResourcePackage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateResourcePackageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVault(
            self,
            request: models.CreateVaultRequest,
            opts: Dict = None,
    ) -> models.CreateVaultResponse:
        """
        This API is used to create a backup vault.
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAccounts(
            self,
            request: models.DeleteAccountsRequest,
            opts: Dict = None,
    ) -> models.DeleteAccountsResponse:
        """
        This API is used to delete user accounts.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAuditRuleTemplates(
            self,
            request: models.DeleteAuditRuleTemplatesRequest,
            opts: Dict = None,
    ) -> models.DeleteAuditRuleTemplatesResponse:
        """
        This API is used to delete audit rule templates.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAuditRuleTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAuditRuleTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteBackup(
            self,
            request: models.DeleteBackupRequest,
            opts: Dict = None,
    ) -> models.DeleteBackupResponse:
        """
        This API is used to delete a manual backup for a cluster. Auto-backups cannot be deleted.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteBackup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteBackupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteBackupVault(
            self,
            request: models.DeleteBackupVaultRequest,
            opts: Dict = None,
    ) -> models.DeleteBackupVaultResponse:
        """
        Delete the specified backup file from the backup safe.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteBackupVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteBackupVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCLSDelivery(
            self,
            request: models.DeleteCLSDeliveryRequest,
            opts: Dict = None,
    ) -> models.DeleteCLSDeliveryResponse:
        """
        This API is used to delete log delivery.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCLSDelivery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCLSDeliveryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteClusterDatabase(
            self,
            request: models.DeleteClusterDatabaseRequest,
            opts: Dict = None,
    ) -> models.DeleteClusterDatabaseResponse:
        """
        This API is used to delete a database.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteClusterDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteClusterDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteClusterSaveBackup(
            self,
            request: models.DeleteClusterSaveBackupRequest,
            opts: Dict = None,
    ) -> models.DeleteClusterSaveBackupResponse:
        """
        This API is used to delete residual backups for a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteClusterSaveBackup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteClusterSaveBackupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteLibraDBCluster(
            self,
            request: models.DeleteLibraDBClusterRequest,
            opts: Dict = None,
    ) -> models.DeleteLibraDBClusterResponse:
        """
        Deleting a TDSQL-C Analysis Cluster
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteLibraDBCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteLibraDBClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteLibraDBClusterAccounts(
            self,
            request: models.DeleteLibraDBClusterAccountsRequest,
            opts: Dict = None,
    ) -> models.DeleteLibraDBClusterAccountsResponse:
        """
        This API is used to delete cluster accounts.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteLibraDBClusterAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteLibraDBClusterAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteParamTemplate(
            self,
            request: models.DeleteParamTemplateRequest,
            opts: Dict = None,
    ) -> models.DeleteParamTemplateResponse:
        """
        This API is used to delete a user-created parameter template.
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteParamTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteParamTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVaults(
            self,
            request: models.DeleteVaultsRequest,
            opts: Dict = None,
    ) -> models.DeleteVaultsResponse:
        """
        Bulk deletion of backup safes
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVaults"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVaultsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAccountPrivileges(
            self,
            request: models.DescribeAccountPrivilegesRequest,
            opts: Dict = None,
    ) -> models.DescribeAccountPrivilegesResponse:
        """
        This API is used to query the permissions of an account.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAccountPrivileges"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAccountPrivilegesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAccounts(
            self,
            request: models.DescribeAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeAccountsResponse:
        """
        This API is used to query the database account list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAuditInstanceList(
            self,
            request: models.DescribeAuditInstanceListRequest,
            opts: Dict = None,
    ) -> models.DescribeAuditInstanceListResponse:
        """
        This API is used to obtain the instance list of database audit.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAuditInstanceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAuditInstanceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAuditLogs(
            self,
            request: models.DescribeAuditLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeAuditLogsResponse:
        """
        This API is used to query database audit logs.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAuditLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAuditLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAuditRuleTemplates(
            self,
            request: models.DescribeAuditRuleTemplatesRequest,
            opts: Dict = None,
    ) -> models.DescribeAuditRuleTemplatesResponse:
        """
        This API is used to query the information of audit rule templates.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAuditRuleTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAuditRuleTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAuditRuleWithInstanceIds(
            self,
            request: models.DescribeAuditRuleWithInstanceIdsRequest,
            opts: Dict = None,
    ) -> models.DescribeAuditRuleWithInstanceIdsResponse:
        """
        This API is used to obtain audit rules of the instance.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAuditRuleWithInstanceIds"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAuditRuleWithInstanceIdsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupConfig(
            self,
            request: models.DescribeBackupConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupConfigResponse:
        """
        This API is used to obtain the backup configuration information of a specified cluster, including the full backup time period and backup file retention time.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupDownloadRestriction(
            self,
            request: models.DescribeBackupDownloadRestrictionRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupDownloadRestrictionResponse:
        """
        This API is used to query the default backup download access restrictions configured by the user in the current region.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupDownloadRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupDownloadRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupDownloadUrl(
            self,
            request: models.DescribeBackupDownloadUrlRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupDownloadUrlResponse:
        """
        This API is used to query the download URL of cluster backup files.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupDownloadUrl"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupDownloadUrlResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupDownloadUserRestriction(
            self,
            request: models.DescribeBackupDownloadUserRestrictionRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupDownloadUserRestrictionResponse:
        """
        This API is used to query the default backup download access restrictions for user-level settings in the current region.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupDownloadUserRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupDownloadUserRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupList(
            self,
            request: models.DescribeBackupListRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupListResponse:
        """
        This API is used to query the backup file list of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupListByVault(
            self,
            request: models.DescribeBackupListByVaultRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupListByVaultResponse:
        """
        Query backup file list based on safe ID
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupListByVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupListByVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBackupOverview(
            self,
            request: models.DescribeBackupOverviewRequest,
            opts: Dict = None,
    ) -> models.DescribeBackupOverviewResponse:
        """
        This API is used to query the backup usage overview.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBackupOverview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBackupOverviewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBinlogConfig(
            self,
            request: models.DescribeBinlogConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeBinlogConfigResponse:
        """
        This API is used to query the binlog configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBinlogConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBinlogConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBinlogDownloadUrl(
            self,
            request: models.DescribeBinlogDownloadUrlRequest,
            opts: Dict = None,
    ) -> models.DescribeBinlogDownloadUrlResponse:
        """
        This API is used to query the download URL of a Binlog.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBinlogDownloadUrl"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBinlogDownloadUrlResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBinlogListByVault(
            self,
            request: models.DescribeBinlogListByVaultRequest,
            opts: Dict = None,
    ) -> models.DescribeBinlogListByVaultResponse:
        """
        Queries binlog backups in a vault
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBinlogListByVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBinlogListByVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBinlogSaveDays(
            self,
            request: models.DescribeBinlogSaveDaysRequest,
            opts: Dict = None,
    ) -> models.DescribeBinlogSaveDaysResponse:
        """
        This API is used to query the Binlog retention days of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBinlogSaveDays"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBinlogSaveDaysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBinlogs(
            self,
            request: models.DescribeBinlogsRequest,
            opts: Dict = None,
    ) -> models.DescribeBinlogsResponse:
        """
        This API is used to query the Binlog list of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBinlogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBinlogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeChangedParamsAfterUpgrade(
            self,
            request: models.DescribeChangedParamsAfterUpgradeRequest,
            opts: Dict = None,
    ) -> models.DescribeChangedParamsAfterUpgradeResponse:
        """
        This API is used to query the parameter comparison for scaling.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeChangedParamsAfterUpgrade"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeChangedParamsAfterUpgradeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterDatabaseTables(
            self,
            request: models.DescribeClusterDatabaseTablesRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterDatabaseTablesResponse:
        """
        Access the table list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterDatabaseTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterDatabaseTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterDatabases(
            self,
            request: models.DescribeClusterDatabasesRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterDatabasesResponse:
        """
        This API is used to obtain the cluster database list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterDetail(
            self,
            request: models.DescribeClusterDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterDetailResponse:
        """
        This API is used to display cluster details.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterDetailDatabases(
            self,
            request: models.DescribeClusterDetailDatabasesRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterDetailDatabasesResponse:
        """
        This API is used to query the database list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterDetailDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterDetailDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterInstanceGroups(
            self,
            request: models.DescribeClusterInstanceGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterInstanceGroupsResponse:
        """
        This API is used to query instance group information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterInstanceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterInstanceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterInstanceGrps(
            self,
            request: models.DescribeClusterInstanceGrpsRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterInstanceGrpsResponse:
        """
        This API is used to query instance group information. This API is deprecated. DescribeClusterInstanceGroups is recommended.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterInstanceGrps"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterInstanceGrpsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterParams(
            self,
            request: models.DescribeClusterParamsRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterParamsResponse:
        """
        This API is used to query cluster parameters.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterParams"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterParamsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterPasswordComplexity(
            self,
            request: models.DescribeClusterPasswordComplexityRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterPasswordComplexityResponse:
        """
        This API is used to view the password complexity details of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterPasswordComplexity"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterPasswordComplexityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterReadOnly(
            self,
            request: models.DescribeClusterReadOnlyRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterReadOnlyResponse:
        """
        This API is used to query the cluster read-only switch.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterReadOnly"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterReadOnlyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterStorageAutoExpand(
            self,
            request: models.DescribeClusterStorageAutoExpandRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterStorageAutoExpandResponse:
        """
        This API is used to query the automated storage expansion configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterStorageAutoExpand"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterStorageAutoExpandResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusterTransparentEncryptInfo(
            self,
            request: models.DescribeClusterTransparentEncryptInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeClusterTransparentEncryptInfoResponse:
        """
        Queries cluster transparent encryption information
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusterTransparentEncryptInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClusterTransparentEncryptInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeClusters(
            self,
            request: models.DescribeClustersRequest,
            opts: Dict = None,
    ) -> models.DescribeClustersResponse:
        """
        This API is used to describe clusters.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDBSecurityGroups(
            self,
            request: models.DescribeDBSecurityGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeDBSecurityGroupsResponse:
        """
        This API is used to query instance security group information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDBSecurityGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDBSecurityGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeFlow(
            self,
            request: models.DescribeFlowRequest,
            opts: Dict = None,
    ) -> models.DescribeFlowResponse:
        """
        This API is used to query task flow information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeFlow"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeFlowResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceCLSLogDelivery(
            self,
            request: models.DescribeInstanceCLSLogDeliveryRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceCLSLogDeliveryResponse:
        """
        This API is used to query instance log delivery information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceCLSLogDelivery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceCLSLogDeliveryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceDetail(
            self,
            request: models.DescribeInstanceDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceDetailResponse:
        """
        This API is used to query instance details.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceErrorLogs(
            self,
            request: models.DescribeInstanceErrorLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceErrorLogsResponse:
        """
        This API is used to query the list of instance error logs.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceErrorLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceErrorLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceParams(
            self,
            request: models.DescribeInstanceParamsRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceParamsResponse:
        """
        This API is used to query the instance parameter list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceParams"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceParamsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceServerlessQuota(
            self,
            request: models.DescribeInstanceServerlessQuotaRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceServerlessQuotaResponse:
        """
        This API is used to query the serverless elastic configuration of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceServerlessQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceServerlessQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceSlowQueries(
            self,
            request: models.DescribeInstanceSlowQueriesRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceSlowQueriesResponse:
        """
        This API is used to query the slow log details of an instance. Subject to platform return size limits, return results may be truncated if they are too large.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceSlowQueries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceSlowQueriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceSpecs(
            self,
            request: models.DescribeInstanceSpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceSpecsResponse:
        """
        This API is used to query the instance specifications available for purchase on the purchase page.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceSpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceSpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceSpecsByOperationType(
            self,
            request: models.DescribeInstanceSpecsByOperationTypeRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceSpecsByOperationTypeResponse:
        """
        Query instance specifications according to the operation type.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceSpecsByOperationType"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceSpecsByOperationTypeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstances(
            self,
            request: models.DescribeInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeInstancesResponse:
        """
        This API is used to query the instance list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstancesWithinSameCluster(
            self,
            request: models.DescribeInstancesWithinSameClusterRequest,
            opts: Dict = None,
    ) -> models.DescribeInstancesWithinSameClusterResponse:
        """
        This API is used to query the instance list under the same cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstancesWithinSameCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstancesWithinSameClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeIntegrateTask(
            self,
            request: models.DescribeIntegrateTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeIntegrateTaskResponse:
        """
        This API is used to query cluster tasks.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeIntegrateTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeIntegrateTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeIsolatedInstances(
            self,
            request: models.DescribeIsolatedInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeIsolatedInstancesResponse:
        """
        This API is used to query the recycle bin instance list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeIsolatedInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeIsolatedInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusterAccountAllPrivileges(
            self,
            request: models.DescribeLibraDBClusterAccountAllPrivilegesRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClusterAccountAllPrivilegesResponse:
        """
        This API is used to query and analyze all permissions of a cluster account.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusterAccountAllPrivileges"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClusterAccountAllPrivilegesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusterAccountPrivileges(
            self,
            request: models.DescribeLibraDBClusterAccountPrivilegesRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClusterAccountPrivilegesResponse:
        """
        This API is used to query the permissions of a cluster account.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusterAccountPrivileges"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClusterAccountPrivilegesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusterAccounts(
            self,
            request: models.DescribeLibraDBClusterAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClusterAccountsResponse:
        """
        This API is used to query and analyze cluster accounts.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusterAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClusterAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusterAutoMapRule(
            self,
            request: models.DescribeLibraDBClusterAutoMapRuleRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClusterAutoMapRuleResponse:
        """
        This API is used to view advanced mapping rules for an analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusterAutoMapRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClusterAutoMapRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusterDetail(
            self,
            request: models.DescribeLibraDBClusterDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClusterDetailResponse:
        """
        Queries TDSQL-C analysis cluster information
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusterDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClusterDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusterTableMapping(
            self,
            request: models.DescribeLibraDBClusterTableMappingRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClusterTableMappingResponse:
        """
        This API is used to view the mapping relationship between databases and tables in an analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusterTableMapping"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClusterTableMappingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBClusters(
            self,
            request: models.DescribeLibraDBClustersRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBClustersResponse:
        """
        This API is used to query the list of analysis clusters.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBDataSource(
            self,
            request: models.DescribeLibraDBDataSourceRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBDataSourceResponse:
        """
        This API is used to query source instance information of the analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBDataSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBDataSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBForwardConfig(
            self,
            request: models.DescribeLibraDBForwardConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBForwardConfigResponse:
        """
        This API is used to query the forwarding parameters of the analysis engine.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBForwardConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBForwardConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBInstanceDetail(
            self,
            request: models.DescribeLibraDBInstanceDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBInstanceDetailResponse:
        """
        This API is used to query read-only analysis engine details.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBInstanceDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBInstanceDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBInstanceSpecs(
            self,
            request: models.DescribeLibraDBInstanceSpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBInstanceSpecsResponse:
        """
        This API is used to query the specification information list supported for read-only analysis engines in the region.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBInstanceSpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBInstanceSpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBSlowLogs(
            self,
            request: models.DescribeLibraDBSlowLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBSlowLogsResponse:
        """
        This API is used to query slow SQL details of the read-only analysis engine.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBSlowLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBSlowLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLibraDBVersion(
            self,
            request: models.DescribeLibraDBVersionRequest,
            opts: Dict = None,
    ) -> models.DescribeLibraDBVersionResponse:
        """
        This API is used to query the list of supported versions for the read-only analysis engine.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLibraDBVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLibraDBVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMaintainPeriod(
            self,
            request: models.DescribeMaintainPeriodRequest,
            opts: Dict = None,
    ) -> models.DescribeMaintainPeriodResponse:
        """
        This API is used to query instance maintenance window.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMaintainPeriod"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMaintainPeriodResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeParamTemplateDetail(
            self,
            request: models.DescribeParamTemplateDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeParamTemplateDetailResponse:
        """
        This API is used to query user parameter template details.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeParamTemplateDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeParamTemplateDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeParamTemplates(
            self,
            request: models.DescribeParamTemplatesRequest,
            opts: Dict = None,
    ) -> models.DescribeParamTemplatesResponse:
        """
        This API is used to query all parameter template information under a user-specified product.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeParamTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeParamTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjectSecurityGroups(
            self,
            request: models.DescribeProjectSecurityGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectSecurityGroupsResponse:
        """
        This API is used to query project security group information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjectSecurityGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectSecurityGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProxies(
            self,
            request: models.DescribeProxiesRequest,
            opts: Dict = None,
    ) -> models.DescribeProxiesResponse:
        """
        This API is used to query the database proxy list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProxies"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProxiesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProxyNodes(
            self,
            request: models.DescribeProxyNodesRequest,
            opts: Dict = None,
    ) -> models.DescribeProxyNodesResponse:
        """
        This API is used to query the proxy node list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProxyNodes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProxyNodesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProxySpecs(
            self,
            request: models.DescribeProxySpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeProxySpecsResponse:
        """
        This API is used to query database proxy specifications.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProxySpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProxySpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProxyZoneStocks(
            self,
            request: models.DescribeProxyZoneStocksRequest,
            opts: Dict = None,
    ) -> models.DescribeProxyZoneStocksResponse:
        """
        This API is used to query regional inventory for database proxy.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProxyZoneStocks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProxyZoneStocksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedoLogListByVault(
            self,
            request: models.DescribeRedoLogListByVaultRequest,
            opts: Dict = None,
    ) -> models.DescribeRedoLogListByVaultResponse:
        """
        Query RedoLog backups
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedoLogListByVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedoLogListByVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRedoLogs(
            self,
            request: models.DescribeRedoLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeRedoLogsResponse:
        """
        This API is used to query the redo log list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRedoLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRedoLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourcePackageDetail(
            self,
            request: models.DescribeResourcePackageDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeResourcePackageDetailResponse:
        """
        This API is used to query resource package usage details.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourcePackageDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourcePackageDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourcePackageList(
            self,
            request: models.DescribeResourcePackageListRequest,
            opts: Dict = None,
    ) -> models.DescribeResourcePackageListResponse:
        """
        This API is used to query the resource package list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourcePackageList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourcePackageListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourcePackageSaleSpec(
            self,
            request: models.DescribeResourcePackageSaleSpecRequest,
            opts: Dict = None,
    ) -> models.DescribeResourcePackageSaleSpecResponse:
        """
        This API is used to query resource package specifications.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourcePackageSaleSpec"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourcePackageSaleSpecResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourcesByDealName(
            self,
            request: models.DescribeResourcesByDealNameRequest,
            opts: Dict = None,
    ) -> models.DescribeResourcesByDealNameResponse:
        """
        This API is used to query order associated instances.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourcesByDealName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourcesByDealNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRollbackTimeRange(
            self,
            request: models.DescribeRollbackTimeRangeRequest,
            opts: Dict = None,
    ) -> models.DescribeRollbackTimeRangeResponse:
        """
        This API is used to query the rollback time range.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRollbackTimeRange"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRollbackTimeRangeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSQLExecutionPlan(
            self,
            request: models.DescribeSQLExecutionPlanRequest,
            opts: Dict = None,
    ) -> models.DescribeSQLExecutionPlanResponse:
        """
        This API is used to query the details of a query execution plan.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSQLExecutionPlan"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSQLExecutionPlanResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSSLStatus(
            self,
            request: models.DescribeSSLStatusRequest,
            opts: Dict = None,
    ) -> models.DescribeSSLStatusResponse:
        """
        This API is used to query the SSL status of an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSSLStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSSLStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSaveBackupClusters(
            self,
            request: models.DescribeSaveBackupClustersRequest,
            opts: Dict = None,
    ) -> models.DescribeSaveBackupClustersResponse:
        """
        This API is used to query legacy backup cluster information.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSaveBackupClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSaveBackupClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeServerlessInstanceSpecs(
            self,
            request: models.DescribeServerlessInstanceSpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeServerlessInstanceSpecsResponse:
        """
        Query the available specifications of a Serverless instance
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeServerlessInstanceSpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeServerlessInstanceSpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeServerlessStrategy(
            self,
            request: models.DescribeServerlessStrategyRequest,
            opts: Dict = None,
    ) -> models.DescribeServerlessStrategyResponse:
        """
        Queries a serverless policy.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeServerlessStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeServerlessStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSlaveZones(
            self,
            request: models.DescribeSlaveZonesRequest,
            opts: Dict = None,
    ) -> models.DescribeSlaveZonesResponse:
        """
        Query the secondary AZ
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSlaveZones"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSlaveZonesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSupportProxyVersion(
            self,
            request: models.DescribeSupportProxyVersionRequest,
            opts: Dict = None,
    ) -> models.DescribeSupportProxyVersionResponse:
        """
        This API is used to query supported database proxy versions.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSupportProxyVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSupportProxyVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTasks(
            self,
            request: models.DescribeTasksRequest,
            opts: Dict = None,
    ) -> models.DescribeTasksResponse:
        """
        This API is used to query the task list.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVaultBackupClusterInfo(
            self,
            request: models.DescribeVaultBackupClusterInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeVaultBackupClusterInfoResponse:
        """
        This API is used to query the cluster information list associated with a backup safe.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVaultBackupClusterInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVaultBackupClusterInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVaults(
            self,
            request: models.DescribeVaultsRequest,
            opts: Dict = None,
    ) -> models.DescribeVaultsResponse:
        """
        Queries the backup vault list, supporting pagination, filtering, and sorting.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVaults"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVaultsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZones(
            self,
            request: models.DescribeZonesRequest,
            opts: Dict = None,
    ) -> models.DescribeZonesResponse:
        """
        This API is used to query the information of marketable regional availability zones.
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZones"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZonesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DisassociateSecurityGroups(
            self,
            request: models.DisassociateSecurityGroupsRequest,
            opts: Dict = None,
    ) -> models.DisassociateSecurityGroupsResponse:
        """
        This API is used to unbind cloud resources from security groups in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "DisassociateSecurityGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DisassociateSecurityGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DownloadLibraDBClusterList(
            self,
            request: models.DownloadLibraDBClusterListRequest,
            opts: Dict = None,
    ) -> models.DownloadLibraDBClusterListResponse:
        """
        Download the analysis cluster list
        """
        
        kwargs = {}
        kwargs["action"] = "DownloadLibraDBClusterList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DownloadLibraDBClusterListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportInstanceErrorLogs(
            self,
            request: models.ExportInstanceErrorLogsRequest,
            opts: Dict = None,
    ) -> models.ExportInstanceErrorLogsResponse:
        """
        This API is used to export instance error logs.
        """
        
        kwargs = {}
        kwargs["action"] = "ExportInstanceErrorLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportInstanceErrorLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportInstanceSlowQueries(
            self,
            request: models.ExportInstanceSlowQueriesRequest,
            opts: Dict = None,
    ) -> models.ExportInstanceSlowQueriesResponse:
        """
        This API is used to export slow logs of an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "ExportInstanceSlowQueries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportInstanceSlowQueriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportResourcePackageDeductDetails(
            self,
            request: models.ExportResourcePackageDeductDetailsRequest,
            opts: Dict = None,
    ) -> models.ExportResourcePackageDeductDetailsResponse:
        """
        Export resource package usage details
        """
        
        kwargs = {}
        kwargs["action"] = "ExportResourcePackageDeductDetails"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportResourcePackageDeductDetailsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GrantAccountPrivileges(
            self,
            request: models.GrantAccountPrivilegesRequest,
            opts: Dict = None,
    ) -> models.GrantAccountPrivilegesResponse:
        """
        This API is used to grant account permissions in batches.
        """
        
        kwargs = {}
        kwargs["action"] = "GrantAccountPrivileges"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GrantAccountPrivilegesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def InquirePriceCreate(
            self,
            request: models.InquirePriceCreateRequest,
            opts: Dict = None,
    ) -> models.InquirePriceCreateResponse:
        """
        This API is used to query the price of a newly purchased cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "InquirePriceCreate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.InquirePriceCreateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def InquirePriceModify(
            self,
            request: models.InquirePriceModifyRequest,
            opts: Dict = None,
    ) -> models.InquirePriceModifyResponse:
        """
        Inquires about the price of changing the configuration of a prepaid cluster
        """
        
        kwargs = {}
        kwargs["action"] = "InquirePriceModify"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.InquirePriceModifyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def InquirePriceMultiSpec(
            self,
            request: models.InquirePriceMultiSpecRequest,
            opts: Dict = None,
    ) -> models.InquirePriceMultiSpecResponse:
        """
        This API is used to batch inquire prices.
        """
        
        kwargs = {}
        kwargs["action"] = "InquirePriceMultiSpec"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.InquirePriceMultiSpecResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def InquirePriceRenew(
            self,
            request: models.InquirePriceRenewRequest,
            opts: Dict = None,
    ) -> models.InquirePriceRenewResponse:
        """
        This API is used to query the renewal price of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "InquirePriceRenew"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.InquirePriceRenewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def IsolateCluster(
            self,
            request: models.IsolateClusterRequest,
            opts: Dict = None,
    ) -> models.IsolateClusterResponse:
        """
        This API is used to isolate a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "IsolateCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.IsolateClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def IsolateInstance(
            self,
            request: models.IsolateInstanceRequest,
            opts: Dict = None,
    ) -> models.IsolateInstanceResponse:
        """
        This API is used to isolate an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "IsolateInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.IsolateInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def IsolateLibraDBCluster(
            self,
            request: models.IsolateLibraDBClusterRequest,
            opts: Dict = None,
    ) -> models.IsolateLibraDBClusterResponse:
        """
        Isolate a TDSQL-C analysis cluster
        """
        
        kwargs = {}
        kwargs["action"] = "IsolateLibraDBCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.IsolateLibraDBClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def IsolateLibraDBInstance(
            self,
            request: models.IsolateLibraDBInstanceRequest,
            opts: Dict = None,
    ) -> models.IsolateLibraDBInstanceResponse:
        """
        This API is used to isolate a read-only analysis engine instance.
        """
        
        kwargs = {}
        kwargs["action"] = "IsolateLibraDBInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.IsolateLibraDBInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAccountDescription(
            self,
            request: models.ModifyAccountDescriptionRequest,
            opts: Dict = None,
    ) -> models.ModifyAccountDescriptionResponse:
        """
        This API is used to modify database account description information.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAccountDescription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAccountDescriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAccountHost(
            self,
            request: models.ModifyAccountHostRequest,
            opts: Dict = None,
    ) -> models.ModifyAccountHostResponse:
        """
        This API is used to modify the account host.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAccountHost"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAccountHostResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAccountPrivileges(
            self,
            request: models.ModifyAccountPrivilegesRequest,
            opts: Dict = None,
    ) -> models.ModifyAccountPrivilegesResponse:
        """
        This API is used to modify account database/table permissions.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAccountPrivileges"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAccountPrivilegesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAuditRuleTemplates(
            self,
            request: models.ModifyAuditRuleTemplatesRequest,
            opts: Dict = None,
    ) -> models.ModifyAuditRuleTemplatesResponse:
        """
        This API is used to modify an audit rule template.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAuditRuleTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAuditRuleTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAuditService(
            self,
            request: models.ModifyAuditServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyAuditServiceResponse:
        """
        This API is used to modify the audit log retention period, audit rules, and other service settings of CDB.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAuditService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAuditServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBackupConfig(
            self,
            request: models.ModifyBackupConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyBackupConfigResponse:
        """
        This API is used to modify the backup configuration of a specified cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBackupConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBackupConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBackupDownloadRestriction(
            self,
            request: models.ModifyBackupDownloadRestrictionRequest,
            opts: Dict = None,
    ) -> models.ModifyBackupDownloadRestrictionResponse:
        """
        This API is used to modify the backup file download access restrictions for users in the current region. It can be set to allow downloads from both private and public networks, only private networks, or designated VPCs and IPs within the private network.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBackupDownloadRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBackupDownloadRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBackupDownloadUserRestriction(
            self,
            request: models.ModifyBackupDownloadUserRestrictionRequest,
            opts: Dict = None,
    ) -> models.ModifyBackupDownloadUserRestrictionResponse:
        """
        This API is used to modify the download source limits for backup files of a user in the current region. It can be set to allow downloads from both private and public networks, only from a private network, or from designated VPCs and IPs within a private network.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBackupDownloadUserRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBackupDownloadUserRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBackupName(
            self,
            request: models.ModifyBackupNameRequest,
            opts: Dict = None,
    ) -> models.ModifyBackupNameResponse:
        """
        This API is used to modify the backup file remark name.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBackupName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBackupNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBinlogConfig(
            self,
            request: models.ModifyBinlogConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyBinlogConfigResponse:
        """
        This API is used to modify the Binlog configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBinlogConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBinlogConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBinlogSaveDays(
            self,
            request: models.ModifyBinlogSaveDaysRequest,
            opts: Dict = None,
    ) -> models.ModifyBinlogSaveDaysResponse:
        """
        This API is used to modify the retention days of cluster binlogs.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBinlogSaveDays"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBinlogSaveDaysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterBinlogRedoLogAutoCopyVault(
            self,
            request: models.ModifyClusterBinlogRedoLogAutoCopyVaultRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterBinlogRedoLogAutoCopyVaultResponse:
        """
        Modify the configuration for automatically copying cluster Binlog and RedoLog to the safe.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterBinlogRedoLogAutoCopyVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterBinlogRedoLogAutoCopyVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterDatabase(
            self,
            request: models.ModifyClusterDatabaseRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterDatabaseResponse:
        """
        This API is used to modify account authorization for a database.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterGlobalEncryption(
            self,
            request: models.ModifyClusterGlobalEncryptionRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterGlobalEncryptionResponse:
        """
        Toggle global encryption
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterGlobalEncryption"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterGlobalEncryptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterLevel(
            self,
            request: models.ModifyClusterLevelRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterLevelResponse:
        """
        Modify cluster
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterLevel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterLevelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterName(
            self,
            request: models.ModifyClusterNameRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterNameResponse:
        """
        This API is used to modify cluster names.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterParam(
            self,
            request: models.ModifyClusterParamRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterParamResponse:
        """
        This API is used to modify cluster parameters.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterParam"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterParamResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterPasswordComplexity(
            self,
            request: models.ModifyClusterPasswordComplexityRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterPasswordComplexityResponse:
        """
        This API is used to modify or enable cluster password complexity.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterPasswordComplexity"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterPasswordComplexityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterReadOnly(
            self,
            request: models.ModifyClusterReadOnlyRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterReadOnlyResponse:
        """
        This API is used to modify the read-only switch of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterReadOnly"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterReadOnlyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyClusterSlaveZone(
            self,
            request: models.ModifyClusterSlaveZoneRequest,
            opts: Dict = None,
    ) -> models.ModifyClusterSlaveZoneResponse:
        """
        This API is used to modify the replica AZ of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyClusterSlaveZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyClusterSlaveZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDBInstanceSecurityGroups(
            self,
            request: models.ModifyDBInstanceSecurityGroupsRequest,
            opts: Dict = None,
    ) -> models.ModifyDBInstanceSecurityGroupsResponse:
        """
        This API is used to modify the security group bound to the instance.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDBInstanceSecurityGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDBInstanceSecurityGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyInstanceName(
            self,
            request: models.ModifyInstanceNameRequest,
            opts: Dict = None,
    ) -> models.ModifyInstanceNameResponse:
        """
        This API is used to modify instance name.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyInstanceName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyInstanceNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyInstanceParam(
            self,
            request: models.ModifyInstanceParamRequest,
            opts: Dict = None,
    ) -> models.ModifyInstanceParamResponse:
        """
        This API is used to modify instance parameters.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyInstanceParam"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyInstanceParamResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyInstanceUpgradeLimitDays(
            self,
            request: models.ModifyInstanceUpgradeLimitDaysRequest,
            opts: Dict = None,
    ) -> models.ModifyInstanceUpgradeLimitDaysResponse:
        """
        This API is used to modify the upgrade time limit for the kernel minor version of an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyInstanceUpgradeLimitDays"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyInstanceUpgradeLimitDaysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterAccountDescription(
            self,
            request: models.ModifyLibraDBClusterAccountDescriptionRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterAccountDescriptionResponse:
        """
        This API is used to modify the account description of an analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterAccountDescription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterAccountDescriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterAccountHost(
            self,
            request: models.ModifyLibraDBClusterAccountHostRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterAccountHostResponse:
        """
        This API is used to modify the login host info of an analysis cluster account.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterAccountHost"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterAccountHostResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterAccountPrivilege(
            self,
            request: models.ModifyLibraDBClusterAccountPrivilegeRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterAccountPrivilegeResponse:
        """
        This API is used to modify account permissions of an analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterAccountPrivilege"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterAccountPrivilegeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterDataSource(
            self,
            request: models.ModifyLibraDBClusterDataSourceRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterDataSourceResponse:
        """
        This API is used to modify the data source of a TDSQL-C analytical cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterDataSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterDataSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterName(
            self,
            request: models.ModifyLibraDBClusterNameRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterNameResponse:
        """
        Modify the analytical cluster name
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterProject(
            self,
            request: models.ModifyLibraDBClusterProjectRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterProjectResponse:
        """
        Modifies the project ID of an analysis cluster
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBClusterReplicationObject(
            self,
            request: models.ModifyLibraDBClusterReplicationObjectRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBClusterReplicationObjectResponse:
        """
        This API is used to modify the sync objects of an analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBClusterReplicationObject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBClusterReplicationObjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyLibraDBForwardConfig(
            self,
            request: models.ModifyLibraDBForwardConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyLibraDBForwardConfigResponse:
        """
        This API is used to modify the automatic forwarding parameters of a read-only analysis instance.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyLibraDBForwardConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyLibraDBForwardConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyMaintainPeriodConfig(
            self,
            request: models.ModifyMaintainPeriodConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyMaintainPeriodConfigResponse:
        """
        This API is used to modify the maintenance time configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyMaintainPeriodConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyMaintainPeriodConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyParamTemplate(
            self,
            request: models.ModifyParamTemplateRequest,
            opts: Dict = None,
    ) -> models.ModifyParamTemplateResponse:
        """
        This API is used to modify user parameter templates.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyParamTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyParamTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProxyDesc(
            self,
            request: models.ModifyProxyDescRequest,
            opts: Dict = None,
    ) -> models.ModifyProxyDescResponse:
        """
        This API is used to modify the description of a database proxy.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProxyDesc"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProxyDescResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProxyRwSplit(
            self,
            request: models.ModifyProxyRwSplitRequest,
            opts: Dict = None,
    ) -> models.ModifyProxyRwSplitResponse:
        """
        This API is used to configure read-write separation for database proxy.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProxyRwSplit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProxyRwSplitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyResourcePackageClusters(
            self,
            request: models.ModifyResourcePackageClustersRequest,
            opts: Dict = None,
    ) -> models.ModifyResourcePackageClustersResponse:
        """
        This API is used to modify the binding relationship between a resource package and clusters.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyResourcePackageClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyResourcePackageClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyResourcePackageName(
            self,
            request: models.ModifyResourcePackageNameRequest,
            opts: Dict = None,
    ) -> models.ModifyResourcePackageNameResponse:
        """
        This API is used to modify resource package name.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyResourcePackageName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyResourcePackageNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyResourcePackagesDeductionPriority(
            self,
            request: models.ModifyResourcePackagesDeductionPriorityRequest,
            opts: Dict = None,
    ) -> models.ModifyResourcePackagesDeductionPriorityResponse:
        """
        Modify the deduction priority of bound resource packages.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyResourcePackagesDeductionPriority"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyResourcePackagesDeductionPriorityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySSL(
            self,
            request: models.ModifySSLRequest,
            opts: Dict = None,
    ) -> models.ModifySSLResponse:
        """
        This API is used to replace an SSL certificate.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySSL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySSLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyServerlessStrategy(
            self,
            request: models.ModifyServerlessStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyServerlessStrategyResponse:
        """
        Modify a serverless policy
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyServerlessStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyServerlessStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySnapBackupCrossRegionConfig(
            self,
            request: models.ModifySnapBackupCrossRegionConfigRequest,
            opts: Dict = None,
    ) -> models.ModifySnapBackupCrossRegionConfigResponse:
        """
        This API is used to modify the cross-region configuration for snapshot backup of a specified cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySnapBackupCrossRegionConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySnapBackupCrossRegionConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyVault(
            self,
            request: models.ModifyVaultRequest,
            opts: Dict = None,
    ) -> models.ModifyVaultResponse:
        """
        Modify the configuration of a backup safe, including the name, description, retention duration, encryption key, and lock time.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyVault"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyVaultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyVipVport(
            self,
            request: models.ModifyVipVportRequest,
            opts: Dict = None,
    ) -> models.ModifyVipVportResponse:
        """
        This API is used to modify the ip and port of an instance group.
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyVipVport"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyVipVportResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OfflineCluster(
            self,
            request: models.OfflineClusterRequest,
            opts: Dict = None,
    ) -> models.OfflineClusterResponse:
        """
        This API is used to terminate clusters.
        """
        
        kwargs = {}
        kwargs["action"] = "OfflineCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OfflineClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OfflineInstance(
            self,
            request: models.OfflineInstanceRequest,
            opts: Dict = None,
    ) -> models.OfflineInstanceResponse:
        """
        This API is used to destroy an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "OfflineInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OfflineInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OfflineLibraDBCluster(
            self,
            request: models.OfflineLibraDBClusterRequest,
            opts: Dict = None,
    ) -> models.OfflineLibraDBClusterResponse:
        """
        This API is used to decommission an analysis cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "OfflineLibraDBCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OfflineLibraDBClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OfflineLibraDBInstance(
            self,
            request: models.OfflineLibraDBInstanceRequest,
            opts: Dict = None,
    ) -> models.OfflineLibraDBInstanceResponse:
        """
        This API is used to decommission a read-only analysis engine instance.
        """
        
        kwargs = {}
        kwargs["action"] = "OfflineLibraDBInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OfflineLibraDBInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenAIOptimizer(
            self,
            request: models.OpenAIOptimizerRequest,
            opts: Dict = None,
    ) -> models.OpenAIOptimizerResponse:
        """
        This API is used to enable the AI optimizer switch for an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenAIOptimizer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenAIOptimizerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenAuditService(
            self,
            request: models.OpenAuditServiceRequest,
            opts: Dict = None,
    ) -> models.OpenAuditServiceResponse:
        """
        This API is used to enable the database audit service for an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenAuditService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenAuditServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenClusterPasswordComplexity(
            self,
            request: models.OpenClusterPasswordComplexityRequest,
            opts: Dict = None,
    ) -> models.OpenClusterPasswordComplexityResponse:
        """
        This API is used to enable the custom password complexity feature.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenClusterPasswordComplexity"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenClusterPasswordComplexityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenClusterReadOnlyInstanceGroupAccess(
            self,
            request: models.OpenClusterReadOnlyInstanceGroupAccessRequest,
            opts: Dict = None,
    ) -> models.OpenClusterReadOnlyInstanceGroupAccessResponse:
        """
        This API is used to enable read-only instance group access.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenClusterReadOnlyInstanceGroupAccess"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenClusterReadOnlyInstanceGroupAccessResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenClusterTransparentEncrypt(
            self,
            request: models.OpenClusterTransparentEncryptRequest,
            opts: Dict = None,
    ) -> models.OpenClusterTransparentEncryptResponse:
        """
        Enable transparent encryption for the cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenClusterTransparentEncrypt"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenClusterTransparentEncryptResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenReadOnlyInstanceExclusiveAccess(
            self,
            request: models.OpenReadOnlyInstanceExclusiveAccessRequest,
            opts: Dict = None,
    ) -> models.OpenReadOnlyInstanceExclusiveAccessResponse:
        """
        This API is used to enable dedicated access groups for read-only instances.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenReadOnlyInstanceExclusiveAccess"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenReadOnlyInstanceExclusiveAccessResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenSSL(
            self,
            request: models.OpenSSLRequest,
            opts: Dict = None,
    ) -> models.OpenSSLResponse:
        """
        This API is used to enable SSL encryption.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenSSL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenSSLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenWan(
            self,
            request: models.OpenWanRequest,
            opts: Dict = None,
    ) -> models.OpenWanResponse:
        """
        This API is used to enable public network access.
        """
        
        kwargs = {}
        kwargs["action"] = "OpenWan"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenWanResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PauseServerless(
            self,
            request: models.PauseServerlessRequest,
            opts: Dict = None,
    ) -> models.PauseServerlessResponse:
        """
        This API is used to suspend a serverless cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "PauseServerless"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PauseServerlessResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RefundResourcePackage(
            self,
            request: models.RefundResourcePackageRequest,
            opts: Dict = None,
    ) -> models.RefundResourcePackageResponse:
        """
        This API is used to refund a resource package.
        """
        
        kwargs = {}
        kwargs["action"] = "RefundResourcePackage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RefundResourcePackageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ReloadBalanceProxyNode(
            self,
            request: models.ReloadBalanceProxyNodeRequest,
            opts: Dict = None,
    ) -> models.ReloadBalanceProxyNodeResponse:
        """
        This API is used to load balance database proxy.
        """
        
        kwargs = {}
        kwargs["action"] = "ReloadBalanceProxyNode"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ReloadBalanceProxyNodeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveClusterSlaveZone(
            self,
            request: models.RemoveClusterSlaveZoneRequest,
            opts: Dict = None,
    ) -> models.RemoveClusterSlaveZoneResponse:
        """
        This API is used to disable multi-AZ deployment for a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveClusterSlaveZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveClusterSlaveZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RenewClusters(
            self,
            request: models.RenewClustersRequest,
            opts: Dict = None,
    ) -> models.RenewClustersResponse:
        """
        Renew a cluster
        """
        
        kwargs = {}
        kwargs["action"] = "RenewClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RenewClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RenewLibraDBClusters(
            self,
            request: models.RenewLibraDBClustersRequest,
            opts: Dict = None,
    ) -> models.RenewLibraDBClustersResponse:
        """
        Renews an analysis cluster
        """
        
        kwargs = {}
        kwargs["action"] = "RenewLibraDBClusters"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RenewLibraDBClustersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ReplayInstanceAuditLog(
            self,
            request: models.ReplayInstanceAuditLogRequest,
            opts: Dict = None,
    ) -> models.ReplayInstanceAuditLogResponse:
        """
        Replay instance audit logs
        """
        
        kwargs = {}
        kwargs["action"] = "ReplayInstanceAuditLog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ReplayInstanceAuditLogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ResetAccountPassword(
            self,
            request: models.ResetAccountPasswordRequest,
            opts: Dict = None,
    ) -> models.ResetAccountPasswordResponse:
        """
        This API is used to modify database account passwords.
        """
        
        kwargs = {}
        kwargs["action"] = "ResetAccountPassword"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ResetAccountPasswordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ResetLibraDBClusterAccountPassword(
            self,
            request: models.ResetLibraDBClusterAccountPasswordRequest,
            opts: Dict = None,
    ) -> models.ResetLibraDBClusterAccountPasswordResponse:
        """
        Modifies the account password of an analysis cluster
        """
        
        kwargs = {}
        kwargs["action"] = "ResetLibraDBClusterAccountPassword"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ResetLibraDBClusterAccountPasswordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RestartInstance(
            self,
            request: models.RestartInstanceRequest,
            opts: Dict = None,
    ) -> models.RestartInstanceResponse:
        """
        This API is used to reboot an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "RestartInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RestartInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RestartLibraDBInstance(
            self,
            request: models.RestartLibraDBInstanceRequest,
            opts: Dict = None,
    ) -> models.RestartLibraDBInstanceResponse:
        """
        Restart the read-only analysis engine
        """
        
        kwargs = {}
        kwargs["action"] = "RestartLibraDBInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RestartLibraDBInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ResumeServerless(
            self,
            request: models.ResumeServerlessRequest,
            opts: Dict = None,
    ) -> models.ResumeServerlessResponse:
        """
        This API is used to resume a serverless cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "ResumeServerless"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ResumeServerlessResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RollBackCluster(
            self,
            request: models.RollBackClusterRequest,
            opts: Dict = None,
    ) -> models.RollBackClusterResponse:
        """
        This API is used to roll back a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "RollBackCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RollBackClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RollbackToNewCluster(
            self,
            request: models.RollbackToNewClusterRequest,
            opts: Dict = None,
    ) -> models.RollbackToNewClusterResponse:
        """
        This API is used to roll back to a new cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "RollbackToNewCluster"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RollbackToNewClusterResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SearchClusterDatabases(
            self,
            request: models.SearchClusterDatabasesRequest,
            opts: Dict = None,
    ) -> models.SearchClusterDatabasesResponse:
        """
        This API is used to search the cluster database list.
        """
        
        kwargs = {}
        kwargs["action"] = "SearchClusterDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SearchClusterDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SearchClusterTables(
            self,
            request: models.SearchClusterTablesRequest,
            opts: Dict = None,
    ) -> models.SearchClusterTablesResponse:
        """
        This API is used to search the cluster data table list.
        """
        
        kwargs = {}
        kwargs["action"] = "SearchClusterTables"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SearchClusterTablesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SetInstanceServerlessQuota(
            self,
            request: models.SetInstanceServerlessQuotaRequest,
            opts: Dict = None,
    ) -> models.SetInstanceServerlessQuotaResponse:
        """
        This API is used to convert a standard cluster into a Serverless cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "SetInstanceServerlessQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SetInstanceServerlessQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SetLibraDBClusterRenewFlag(
            self,
            request: models.SetLibraDBClusterRenewFlagRequest,
            opts: Dict = None,
    ) -> models.SetLibraDBClusterRenewFlagResponse:
        """
        Set whether to renew a TDSQL-C analysis cluster
        """
        
        kwargs = {}
        kwargs["action"] = "SetLibraDBClusterRenewFlag"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SetLibraDBClusterRenewFlagResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SetRenewFlag(
            self,
            request: models.SetRenewFlagRequest,
            opts: Dict = None,
    ) -> models.SetRenewFlagResponse:
        """
        This API is used to set the auto-renewal feature of an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "SetRenewFlag"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SetRenewFlagResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartCLSDelivery(
            self,
            request: models.StartCLSDeliveryRequest,
            opts: Dict = None,
    ) -> models.StartCLSDeliveryResponse:
        """
        This API is used to enable log delivery.
        """
        
        kwargs = {}
        kwargs["action"] = "StartCLSDelivery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartCLSDeliveryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopCLSDelivery(
            self,
            request: models.StopCLSDeliveryRequest,
            opts: Dict = None,
    ) -> models.StopCLSDeliveryResponse:
        """
        This API is used to disable the log delivery feature.
        """
        
        kwargs = {}
        kwargs["action"] = "StopCLSDelivery"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopCLSDeliveryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SwitchClusterVpc(
            self,
            request: models.SwitchClusterVpcRequest,
            opts: Dict = None,
    ) -> models.SwitchClusterVpcResponse:
        """
        This API is used to replace the cluster vpc.
        """
        
        kwargs = {}
        kwargs["action"] = "SwitchClusterVpc"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SwitchClusterVpcResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SwitchClusterZone(
            self,
            request: models.SwitchClusterZoneRequest,
            opts: Dict = None,
    ) -> models.SwitchClusterZoneResponse:
        """
        This API is used to switch the primary and secondary AZs of a cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "SwitchClusterZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SwitchClusterZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SwitchProxyVpc(
            self,
            request: models.SwitchProxyVpcRequest,
            opts: Dict = None,
    ) -> models.SwitchProxyVpcResponse:
        """
        This API is used to replace the vpc of a database proxy.
        """
        
        kwargs = {}
        kwargs["action"] = "SwitchProxyVpc"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SwitchProxyVpcResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TransferClusterPrepayToPostpay(
            self,
            request: models.TransferClusterPrepayToPostpayRequest,
            opts: Dict = None,
    ) -> models.TransferClusterPrepayToPostpayResponse:
        """
        This API is used to convert a prepaid cluster to a postpaid cluster.
        """
        
        kwargs = {}
        kwargs["action"] = "TransferClusterPrepayToPostpay"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TransferClusterPrepayToPostpayResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TransferClusterZone(
            self,
            request: models.TransferClusterZoneRequest,
            opts: Dict = None,
    ) -> models.TransferClusterZoneResponse:
        """
        This API is used to initiate cross-AZ migration.
        """
        
        kwargs = {}
        kwargs["action"] = "TransferClusterZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TransferClusterZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TransferStoragePrepayToPostpay(
            self,
            request: models.TransferStoragePrepayToPostpayRequest,
            opts: Dict = None,
    ) -> models.TransferStoragePrepayToPostpayResponse:
        """
        This API is used to convert prepaid storage to postpaid storage.
        """
        
        kwargs = {}
        kwargs["action"] = "TransferStoragePrepayToPostpay"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TransferStoragePrepayToPostpayResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindClusterResourcePackages(
            self,
            request: models.UnbindClusterResourcePackagesRequest,
            opts: Dict = None,
    ) -> models.UnbindClusterResourcePackagesResponse:
        """
        This API is used to unbind resource packages from clusters.
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindClusterResourcePackages"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindClusterResourcePackagesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpgradeClusterVersion(
            self,
            request: models.UpgradeClusterVersionRequest,
            opts: Dict = None,
    ) -> models.UpgradeClusterVersionResponse:
        """
        This API is used to update the kernel minor version.
        """
        
        kwargs = {}
        kwargs["action"] = "UpgradeClusterVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpgradeClusterVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpgradeInstance(
            self,
            request: models.UpgradeInstanceRequest,
            opts: Dict = None,
    ) -> models.UpgradeInstanceResponse:
        """
        This API is used to upgrade or downgrade the configuration of an instance.
        """
        
        kwargs = {}
        kwargs["action"] = "UpgradeInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpgradeInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpgradeProxy(
            self,
            request: models.UpgradeProxyRequest,
            opts: Dict = None,
    ) -> models.UpgradeProxyResponse:
        """
        This API is used to upgrade the database proxy configuration.
        """
        
        kwargs = {}
        kwargs["action"] = "UpgradeProxy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpgradeProxyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpgradeProxyVersion(
            self,
            request: models.UpgradeProxyVersionRequest,
            opts: Dict = None,
    ) -> models.UpgradeProxyVersionResponse:
        """
        This API is used to upgrade the database proxy version.
        """
        
        kwargs = {}
        kwargs["action"] = "UpgradeProxyVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpgradeProxyVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)