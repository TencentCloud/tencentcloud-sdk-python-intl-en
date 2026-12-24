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


# CAM signature/authentication error.
AUTHFAILURE = 'AuthFailure'

# AuthFailure.SecretIdNotFound
AUTHFAILURE_SECRETIDNOTFOUND = 'AuthFailure.SecretIdNotFound'

# AuthFailure.UnauthorizedOperation
AUTHFAILURE_UNAUTHORIZEDOPERATION = 'AuthFailure.UnauthorizedOperation'

# DryRun operation means the request will be successful, but the DryRun parameter is passed.
DRYRUNOPERATION = 'DryRunOperation'

# Operation failed.
FAILEDOPERATION = 'FailedOperation'

# FailedOperation.Cls
FAILEDOPERATION_CLS = 'FailedOperation.Cls'

# FailedOperation.ClsConfig
FAILEDOPERATION_CLSCONFIG = 'FailedOperation.ClsConfig'

# FailedOperation.Cos
FAILEDOPERATION_COS = 'FailedOperation.Cos'

# FailedOperation.FailedOperation
FAILEDOPERATION_FAILEDOPERATION = 'FailedOperation.FailedOperation'

# FailedOperation.InternalError
FAILEDOPERATION_INTERNALERROR = 'FailedOperation.InternalError'

# FailedOperation.Plugin
FAILEDOPERATION_PLUGIN = 'FailedOperation.Plugin'

# FailedOperation.Resource
FAILEDOPERATION_RESOURCE = 'FailedOperation.Resource'

# FailedOperation.Role
FAILEDOPERATION_ROLE = 'FailedOperation.Role'

# FailedOperation.Vpc
FAILEDOPERATION_VPC = 'FailedOperation.Vpc'

# Internal error.
INTERNALERROR = 'InternalError'

# InternalError.CLBFailure
INTERNALERROR_CLBFAILURE = 'InternalError.CLBFailure'

# InternalError.CamNoAuth
INTERNALERROR_CAMNOAUTH = 'InternalError.CamNoAuth'

# InternalError.CreateError
INTERNALERROR_CREATEERROR = 'InternalError.CreateError'

# InternalError.DecodeError
INTERNALERROR_DECODEERROR = 'InternalError.DecodeError'

# InternalError.EKSFailure
INTERNALERROR_EKSFAILURE = 'InternalError.EKSFailure'

# InternalError.GetCredential
INTERNALERROR_GETCREDENTIAL = 'InternalError.GetCredential'

# InternalError.GetRoleError
INTERNALERROR_GETROLEERROR = 'InternalError.GetRoleError'

# InternalError.GovernanceFailure
INTERNALERROR_GOVERNANCEFAILURE = 'InternalError.GovernanceFailure'

# InternalError.HttpStatusCodeError
INTERNALERROR_HTTPSTATUSCODEERROR = 'InternalError.HttpStatusCodeError'

# InternalError.IOError
INTERNALERROR_IOERROR = 'InternalError.IOError'

# InternalError.InternalError
INTERNALERROR_INTERNALERROR = 'InternalError.InternalError'

# InternalError.OperationFailed
INTERNALERROR_OPERATIONFAILED = 'InternalError.OperationFailed'

# InternalError.QueryError
INTERNALERROR_QUERYERROR = 'InternalError.QueryError'

# InternalError.TKEClusterNotReady
INTERNALERROR_TKECLUSTERNOTREADY = 'InternalError.TKEClusterNotReady'

# InternalError.TKEFailure
INTERNALERROR_TKEFAILURE = 'InternalError.TKEFailure'

# InternalError.TagFailure
INTERNALERROR_TAGFAILURE = 'InternalError.TagFailure'

# InternalError.UnknownError
INTERNALERROR_UNKNOWNERROR = 'InternalError.UnknownError'

# InternalError.UpdateError
INTERNALERROR_UPDATEERROR = 'InternalError.UpdateError'

# InternalError.VPCFailure
INTERNALERROR_VPCFAILURE = 'InternalError.VPCFailure'

# Invalid filter
INVALIDFILTER = 'InvalidFilter'

# Parameter error.
INVALIDPARAMETER = 'InvalidParameter'

# InvalidParameter.ParseJsonError
INVALIDPARAMETER_PARSEJSONERROR = 'InvalidParameter.ParseJsonError'

# Invalid parameter combination.
INVALIDPARAMETERCOMBINATION = 'InvalidParameterCombination'

# Parameter value error.
INVALIDPARAMETERVALUE = 'InvalidParameterValue'

# InvalidParameterValue.Action
INVALIDPARAMETERVALUE_ACTION = 'InvalidParameterValue.Action'

# InvalidParameterValue.BadRequestFormat
INVALIDPARAMETERVALUE_BADREQUESTFORMAT = 'InvalidParameterValue.BadRequestFormat'

# InvalidParameterValue.BucketName
INVALIDPARAMETERVALUE_BUCKETNAME = 'InvalidParameterValue.BucketName'

# InvalidParameterValue.Cos
INVALIDPARAMETERVALUE_COS = 'InvalidParameterValue.Cos'

# InvalidParameterValue.CreateError
INVALIDPARAMETERVALUE_CREATEERROR = 'InvalidParameterValue.CreateError'

# InvalidParameterValue.Description
INVALIDPARAMETERVALUE_DESCRIPTION = 'InvalidParameterValue.Description'

# InvalidParameterValue.GatewayId
INVALIDPARAMETERVALUE_GATEWAYID = 'InvalidParameterValue.GatewayId'

# InvalidParameterValue.GatewayVersion
INVALIDPARAMETERVALUE_GATEWAYVERSION = 'InvalidParameterValue.GatewayVersion'

# InvalidParameterValue.InvalidParameterValue
INVALIDPARAMETERVALUE_INVALIDPARAMETERVALUE = 'InvalidParameterValue.InvalidParameterValue'

# InvalidParameterValue.InvalidVersionFormat
INVALIDPARAMETERVALUE_INVALIDVERSIONFORMAT = 'InvalidParameterValue.InvalidVersionFormat'

# InvalidParameterValue.KeyNotExist
INVALIDPARAMETERVALUE_KEYNOTEXIST = 'InvalidParameterValue.KeyNotExist'

# InvalidParameterValue.Name
INVALIDPARAMETERVALUE_NAME = 'InvalidParameterValue.Name'

# InvalidParameterValue.ObjectName
INVALIDPARAMETERVALUE_OBJECTNAME = 'InvalidParameterValue.ObjectName'

# InvalidParameterValue.OperationFailed
INVALIDPARAMETERVALUE_OPERATIONFAILED = 'InvalidParameterValue.OperationFailed'

# InvalidParameterValue.Plugin
INVALIDPARAMETERVALUE_PLUGIN = 'InvalidParameterValue.Plugin'

# InvalidParameterValue.QueryError
INVALIDPARAMETERVALUE_QUERYERROR = 'InvalidParameterValue.QueryError'

# Quota validation error code, indicating that the target quota to be modified is lower than the currently used quota.
INVALIDPARAMETERVALUE_QUOTALIMITBELOWUSED = 'InvalidParameterValue.QuotaLimitBelowUsed'

# Period validation error code, indicating that the period quota to be created or modified conflicts with quotas of other period dimensions, with the issue that a short-period quota is higher than a long-period quota.
INVALIDPARAMETERVALUE_QUOTAPERIODCONFLICT = 'InvalidParameterValue.QuotaPeriodConflict'

# InvalidParameterValue.Region
INVALIDPARAMETERVALUE_REGION = 'InvalidParameterValue.Region'

# InvalidParameterValue.ResourceAlreadyExist
INVALIDPARAMETERVALUE_RESOURCEALREADYEXIST = 'InvalidParameterValue.ResourceAlreadyExist'

# InvalidParameterValue.Specification
INVALIDPARAMETERVALUE_SPECIFICATION = 'InvalidParameterValue.Specification'

# InvalidParameterValue.SystemParameter
INVALIDPARAMETERVALUE_SYSTEMPARAMETER = 'InvalidParameterValue.SystemParameter'

# InvalidParameterValue.Type
INVALIDPARAMETERVALUE_TYPE = 'InvalidParameterValue.Type'

# InvalidParameterValue.UpdateError
INVALIDPARAMETERVALUE_UPDATEERROR = 'InvalidParameterValue.UpdateError'

# InvalidParameterValue.VersionDuplicated
INVALIDPARAMETERVALUE_VERSIONDUPLICATED = 'InvalidParameterValue.VersionDuplicated'

# InvalidParameterValue.VersionRequired
INVALIDPARAMETERVALUE_VERSIONREQUIRED = 'InvalidParameterValue.VersionRequired'

# InvalidParameterValue.ZipFile
INVALIDPARAMETERVALUE_ZIPFILE = 'InvalidParameterValue.ZipFile'

# The quota limit is exceeded.
LIMITEXCEEDED = 'LimitExceeded'

# LimitExceeded.LBDomains
LIMITEXCEEDED_LBDOMAINS = 'LimitExceeded.LBDomains'

# LimitExceeded.LimitExceeded
LIMITEXCEEDED_LIMITEXCEEDED = 'LimitExceeded.LimitExceeded'

# Missing parameter error.
MISSINGPARAMETER = 'MissingParameter'

# MissingParameter.CreateError
MISSINGPARAMETER_CREATEERROR = 'MissingParameter.CreateError'

# MissingParameter.MissParameter
MISSINGPARAMETER_MISSPARAMETER = 'MissingParameter.MissParameter'

# MissingParameter.UpdateError
MISSINGPARAMETER_UPDATEERROR = 'MissingParameter.UpdateError'

# Operation denied.
OPERATIONDENIED = 'OperationDenied'

# OperationDenied.BatchKeyPending
OPERATIONDENIED_BATCHKEYPENDING = 'OperationDenied.BatchKeyPending'

# OperationDenied.LimitExceeded
OPERATIONDENIED_LIMITEXCEEDED = 'OperationDenied.LimitExceeded'

# OperationDenied.OperationDenied
OPERATIONDENIED_OPERATIONDENIED = 'OperationDenied.OperationDenied'

# Region error.
REGIONERROR = 'RegionError'

# The number of requests exceeds the frequency limit.
REQUESTLIMITEXCEEDED = 'RequestLimitExceeded'

# The resource is occupied.
RESOURCEINUSE = 'ResourceInUse'

# A global custom guardrail policy already exists for the current gateway.
RESOURCEINUSE_CUSTOMGUARDRAILGLOBAL = 'ResourceInUse.CustomGuardrailGlobal'

# The route or resource is already occupied by another custom guardrail policy.
RESOURCEINUSE_CUSTOMGUARDRAILROUTE = 'ResourceInUse.CustomGuardrailRoute'

# ResourceInUse.GatewayServiceExistGroups
RESOURCEINUSE_GATEWAYSERVICEEXISTGROUPS = 'ResourceInUse.GatewayServiceExistGroups'

# ResourceInUse.GatewayServiceExistRouter
RESOURCEINUSE_GATEWAYSERVICEEXISTROUTER = 'ResourceInUse.GatewayServiceExistRouter'

# ResourceInUse.GatewayServiceGroupExistUpstream
RESOURCEINUSE_GATEWAYSERVICEGROUPEXISTUPSTREAM = 'ResourceInUse.GatewayServiceGroupExistUpstream'

# ResourceInUse.GatewayServiceSourceExistService
RESOURCEINUSE_GATEWAYSERVICESOURCEEXISTSERVICE = 'ResourceInUse.GatewayServiceSourceExistService'

# ResourceInUse.InstancesExistedInService
RESOURCEINUSE_INSTANCESEXISTEDINSERVICE = 'ResourceInUse.InstancesExistedInService'

# ResourceInUse.ServicesExistedInNamespace
RESOURCEINUSE_SERVICESEXISTEDINNAMESPACE = 'ResourceInUse.ServicesExistedInNamespace'

# Insufficient resources.
RESOURCEINSUFFICIENT = 'ResourceInsufficient'

# Resources do not exist.
RESOURCENOTFOUND = 'ResourceNotFound'

# ResourceNotFound.ConfigNotExist
RESOURCENOTFOUND_CONFIGNOTEXIST = 'ResourceNotFound.ConfigNotExist'

# ResourceNotFound.Forbidden
RESOURCENOTFOUND_FORBIDDEN = 'ResourceNotFound.Forbidden'

# ResourceNotFound.InstanceNotFound
RESOURCENOTFOUND_INSTANCENOTFOUND = 'ResourceNotFound.InstanceNotFound'

# ResourceNotFound.ResourceNotFound
RESOURCENOTFOUND_RESOURCENOTFOUND = 'ResourceNotFound.ResourceNotFound'

# The resource is unavailable.
RESOURCEUNAVAILABLE = 'ResourceUnavailable'

# ResourceUnavailable.NotPurchased
RESOURCEUNAVAILABLE_NOTPURCHASED = 'ResourceUnavailable.NotPurchased'

# Resources have been sold out.
RESOURCESSOLDOUT = 'ResourcesSoldOut'

# Unauthorized operation.
UNAUTHORIZEDOPERATION = 'UnauthorizedOperation'

# UnauthorizedOperation.CamNoAuth
UNAUTHORIZEDOPERATION_CAMNOAUTH = 'UnauthorizedOperation.CamNoAuth'

# UnauthorizedOperation.CamPassRoleNotExist
UNAUTHORIZEDOPERATION_CAMPASSROLENOTEXIST = 'UnauthorizedOperation.CamPassRoleNotExist'

# UnauthorizedOperation.ClsNotActivated
UNAUTHORIZEDOPERATION_CLSNOTACTIVATED = 'UnauthorizedOperation.ClsNotActivated'

# UnauthorizedOperation.Uin
UNAUTHORIZEDOPERATION_UIN = 'UnauthorizedOperation.Uin'

# UnauthorizedOperation.UnauthorizedOperation
UNAUTHORIZEDOPERATION_UNAUTHORIZEDOPERATION = 'UnauthorizedOperation.UnauthorizedOperation'

# Unknown parameter error.
UNKNOWNPARAMETER = 'UnknownParameter'

# The operation is not supported.
UNSUPPORTEDOPERATION = 'UnsupportedOperation'

# UnsupportedOperation.GovernanceNotSupportVisible
UNSUPPORTEDOPERATION_GOVERNANCENOTSUPPORTVISIBLE = 'UnsupportedOperation.GovernanceNotSupportVisible'
