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


# DryRun operation. A request will not be successful if the `DryRun` parameter is passed in.
DRYRUNOPERATION = 'DryRunOperation'

# Operation failed.
FAILEDOPERATION = 'FailedOperation'

# Failed to operate the AI API.
FAILEDOPERATION_AITRANSCODEOPTIONFAIL = 'FailedOperation.AiTranscodeOptionFail'

# Failed to change the task status.
FAILEDOPERATION_ALTERTASKSTATE = 'FailedOperation.AlterTaskState'

# You do not have permission to perform this operation.
FAILEDOPERATION_AUTHERROR = 'FailedOperation.AuthError'

# Failed to call the third-party service.
FAILEDOPERATION_CALLOTHERSVRERROR = 'FailedOperation.CallOtherSvrError'

# Failed to call the internal service.
FAILEDOPERATION_CALLOTHERSVRFAILED = 'FailedOperation.CallOtherSvrFailed'

# The canceled stream mix session does not exist.
FAILEDOPERATION_CANCELSESSIONNOTEXIST = 'FailedOperation.CancelSessionNotExist'

# Failed to delete the certificate because it has been issued.
FAILEDOPERATION_CANNOTBEDELETEDISSUED = 'FailedOperation.CannotBeDeletedIssued'

# Free certificates cannot be deleted within one hour of application.
FAILEDOPERATION_CANNOTBEDELETEDWITHINHOUR = 'FailedOperation.CannotBeDeletedWithinHour'

# The certificate already exists.
FAILEDOPERATION_CERTIFICATEEXISTS = 'FailedOperation.CertificateExists'

# The certificate is invalid.
FAILEDOPERATION_CERTIFICATEINVALID = 'FailedOperation.CertificateInvalid'

# The certificate and the private key do not match.
FAILEDOPERATION_CERTIFICATEMISMATCH = 'FailedOperation.CertificateMismatch'

# The certificate does not exist.
FAILEDOPERATION_CERTIFICATENOTFOUND = 'FailedOperation.CertificateNotFound'

# The template is in use.
FAILEDOPERATION_CONFINUSED = 'FailedOperation.ConfInUsed'

# CDN configuration failed.
FAILEDOPERATION_CONFIGCDNFAILED = 'FailedOperation.ConfigCDNFailed'

# The COS bucket does not exist.
FAILEDOPERATION_COSBUCKETNOTEXIST = 'FailedOperation.CosBucketNotExist'

# You don’t have permission to access the COS bucket.
FAILEDOPERATION_COSBUCKETNOTPERMISSION = 'FailedOperation.CosBucketNotPermission'

# The COS role does not exist. Please go to the “Feature Configuration > Live Screencapture & Porn Detection” page of the CSS console to grant the permission.
FAILEDOPERATION_COSROLENOTEXISTS = 'FailedOperation.CosRoleNotExists'

# The domain name cannot be deleted because it incurred traffic in the last 2 days and is in locked state.
FAILEDOPERATION_DELETEDOMAININLOCKEDTIME = 'FailedOperation.DeleteDomainInLockedTime'

# The domain has already been added.
FAILEDOPERATION_DOMAINADDED = 'FailedOperation.DomainAdded'

# Failed to configure the domain rule.
FAILEDOPERATION_DOMAINGSLBFAIL = 'FailedOperation.DomainGslbFail'

# The domain has not been verified.
FAILEDOPERATION_DOMAINNEEDREALNAME = 'FailedOperation.DomainNeedRealName'

# The ownership of the domain has not been verified.
FAILEDOPERATION_DOMAINNEEDVERIFYOWNER = 'FailedOperation.DomainNeedVerifyOwner'

# The number of free certificates exceeded the limit.
FAILEDOPERATION_EXCEEDSFREELIMIT = 'FailedOperation.ExceedsFreeLimit'

# Unable to get the watermark URL.
FAILEDOPERATION_GETPICTUREURLERROR = 'FailedOperation.GetPictureUrlError'

# Failed to get the input stream length and width.
FAILEDOPERATION_GETSTREAMRESOLUTIONERROR = 'FailedOperation.GetStreamResolutionError'

# No live stream.
FAILEDOPERATION_HASNOTLIVINGSTREAM = 'FailedOperation.HasNotLivingStream'

# The number of domain names exceeded the upper limit (100).
FAILEDOPERATION_HOSTOUTLIMIT = 'FailedOperation.HostOutLimit'

# Invalid certificate status.
FAILEDOPERATION_INVALIDCERTIFICATESTATUSCODE = 'FailedOperation.InvalidCertificateStatusCode'

# Invalid parameter.
FAILEDOPERATION_INVALIDPARAM = 'FailedOperation.InvalidParam'

# An exception occurred while manipulating the VOD API.
FAILEDOPERATION_INVOKEVIDEOAPIFAIL = 'FailedOperation.InvokeVideoApiFail'

# The billing platform returned an error of insufficient balance.
FAILEDOPERATION_JIFEINOENOUGHFUND = 'FailedOperation.JiFeiNoEnoughFund'

# The CA system is busy. Try again later.
FAILEDOPERATION_NETWORKERROR = 'FailedOperation.NetworkError'

# You do not have permission to operate this project.
FAILEDOPERATION_NOPROJECTPERMISSION = 'FailedOperation.NoProjectPermission'

# You haven’t completed identity verification.
FAILEDOPERATION_NOREALNAMEAUTH = 'FailedOperation.NoRealNameAuth'

# No record found.
FAILEDOPERATION_NOTFOUND = 'FailedOperation.NotFound'

# The domain’s parent domain has already been added.
FAILEDOPERATION_PARENTDOMAINADDED = 'FailedOperation.ParentDomainAdded'

# Failed to start stream mix.
FAILEDOPERATION_PROCESSMIXERROR = 'FailedOperation.ProcessMixError'

# Failed to query the upload information.
FAILEDOPERATION_QUERYUPLOADINFOFAILED = 'FailedOperation.QueryUploadInfoFailed'

# The rule already exists.
FAILEDOPERATION_RULEALREADYEXIST = 'FailedOperation.RuleAlreadyExist'

# The user has no valid traffic package.
FAILEDOPERATION_SDKNOPACKAGE = 'FailedOperation.SdkNoPackage'

# The stream does not exist.
FAILEDOPERATION_STREAMNOTEXIST = 'FailedOperation.StreamNotExist'

# The domain’s subdomain has already been added.
FAILEDOPERATION_SUBDOMAINADDED = 'FailedOperation.SubDomainAdded'

# Failed to unbind the tag. Try unbinding it manually.
FAILEDOPERATION_TAGUNBINDERROR = 'FailedOperation.TagUnbindError'

# Internal error.
INTERNALERROR = 'InternalError'

# This error is for the API used to add transcoding templates.
INTERNALERROR_ARGSNOTMATCH = 'InternalError.ArgsNotMatch'

# Internal service call error.
INTERNALERROR_CALLOTHERSVRERROR = 'InternalError.CallOtherSvrError'

# Chinese domain names are not supported currently. Please check the domain name format.
INTERNALERROR_CHINESECHARACTERDETECTED = 'InternalError.ChineseCharacterDetected'

# The template is in use.
INTERNALERROR_CONFINUSED = 'InternalError.ConfInUsed'

# The template does not exist.
INTERNALERROR_CONFNOTFOUND = 'InternalError.ConfNotFound'

# The number of templates exceeds the limit.
INTERNALERROR_CONFOUTLIMIT = 'InternalError.ConfOutLimit'

# The configuration does not exist.
INTERNALERROR_CONFIGNOTEXIST = 'InternalError.ConfigNotExist'

# Database connection error.
INTERNALERROR_CONNECTDBERROR = 'InternalError.ConnectDbError'

# The certificate is in use.
INTERNALERROR_CRTDATEINUSING = 'InternalError.CrtDateInUsing'

# The certificate does not exist.
INTERNALERROR_CRTDATENOTFOUND = 'InternalError.CrtDateNotFound'

# The certificate is invalid.
INTERNALERROR_CRTDATENOTLEGAL = 'InternalError.CrtDateNotLegal'

# The certificate has expired.
INTERNALERROR_CRTDATEOVERDUE = 'InternalError.CrtDateOverdue'

# There is no related domain name.
INTERNALERROR_CRTDOMAINNOTFOUND = 'InternalError.CrtDomainNotFound'

# The certificate key does not match.
INTERNALERROR_CRTKEYNOTMATCH = 'InternalError.CrtKeyNotMatch'

# DB Execution Error.
INTERNALERROR_DBERROR = 'InternalError.DBError'

# The domain name is already connected elsewhere. Please check whether the entered domain name is correct, and if yes, you can add it again after successful ownership verification.
INTERNALERROR_DOMAINALREADYEXIST = 'InternalError.DomainAlreadyExist'

# The domain name format is incorrect. Please enter a valid one.
INTERNALERROR_DOMAINFORMATERROR = 'InternalError.DomainFormatError'

# Failed to add the GSLB rule.
INTERNALERROR_DOMAINGSLBFAIL = 'InternalError.DomainGslbFail'

# The domain name is already connected elsewhere. Please check whether the entered domain name is correct, and if yes, you can add it again after successful ownership verification.
INTERNALERROR_DOMAINISFAMOUS = 'InternalError.DomainIsFamous'

# Your domain name is unavailable. Please enter a correct domain name.
INTERNALERROR_DOMAINISLIMITED = 'InternalError.DomainIsLimited'

# The domain name has no ICP filing.
INTERNALERROR_DOMAINNORECORD = 'InternalError.DomainNoRecord'

# The domain name does not exist.
INTERNALERROR_DOMAINNOTEXIST = 'InternalError.DomainNotExist'

# The domain name length exceeds the limit.
INTERNALERROR_DOMAINTOOLONG = 'InternalError.DomainTooLong'

# Error obtaining the user account.
INTERNALERROR_GETBIZIDERROR = 'InternalError.GetBizidError'

# Failed to obtain the configuration.
INTERNALERROR_GETCONFIGERROR = 'InternalError.GetConfigError'

# Failed to get stream information.
INTERNALERROR_GETSTREAMINFOERROR = 'InternalError.GetStreamInfoError'

# Error retrieving live stream source information.
INTERNALERROR_GETUPSTREAMINFOERROR = 'InternalError.GetUpstreamInfoError'

# An error occurred while getting the watermark.
INTERNALERROR_GETWATERMARKERROR = 'InternalError.GetWatermarkError'

# No live stream.
INTERNALERROR_HASNOTLIVINGSTREAM = 'InternalError.HasNotLivingStream'

# Parameter verification failed.
INTERNALERROR_INVALIDINPUT = 'InternalError.InvalidInput'

# Invalid request.
INTERNALERROR_INVALIDREQUEST = 'InternalError.InvalidRequest'

# Account information error.
INTERNALERROR_INVALIDUSER = 'InternalError.InvalidUser'

# The billing platform returned other errors.
INTERNALERROR_JIFEIOTHERERROR = 'InternalError.JiFeiOtherError'

# Internal network error.
INTERNALERROR_NETWORKERROR = 'InternalError.NetworkError'

# The record does not exist.
INTERNALERROR_NOTFOUND = 'InternalError.NotFound'

# There is no permission to operate.
INTERNALERROR_NOTPERMMITOPERAT = 'InternalError.NotPermmitOperat'

# The playback domain name does not exist.
INTERNALERROR_PLAYDOMAINNORECORD = 'InternalError.PlayDomainNoRecord'

# The transcoding template name already exists.
INTERNALERROR_PROCESSORALREADYEXIST = 'InternalError.ProcessorAlreadyExist'

# The push domain name does not exist.
INTERNALERROR_PUSHDOMAINNORECORD = 'InternalError.PushDomainNoRecord'

# Failed to query the playback information by ISP and district.
INTERNALERROR_QUERYPROISPPLAYINFOERROR = 'InternalError.QueryProIspPlayInfoError'

# Failed to query the upload information.
INTERNALERROR_QUERYUPLOADINFOFAILED = 'InternalError.QueryUploadInfoFailed'

# The rule is already configured.
INTERNALERROR_RULEALREADYEXIST = 'InternalError.RuleAlreadyExist'

# The rule is in use.
INTERNALERROR_RULEINUSING = 'InternalError.RuleInUsing'

# The rule does not exist.
INTERNALERROR_RULENOTFOUND = 'InternalError.RuleNotFound'

# The rule exceeds the limit.
INTERNALERROR_RULEOUTLIMIT = 'InternalError.RuleOutLimit'

# Stream status anomaly.
INTERNALERROR_STREAMSTATUSERROR = 'InternalError.StreamStatusError'

# Internal system error.
INTERNALERROR_SYSTEMERROR = 'InternalError.SystemError'

# Data update failed.
INTERNALERROR_UPDATEDATAERROR = 'InternalError.UpdateDataError'

# Failed to add the watermark.
INTERNALERROR_WATERMARKADDERROR = 'InternalError.WatermarkAddError'

# An internal error occurred while modifying the watermark.
INTERNALERROR_WATERMARKEDITERROR = 'InternalError.WatermarkEditError'

# The watermark does not exist.
INTERNALERROR_WATERMARKNOTEXIST = 'InternalError.WatermarkNotExist'

# Parameter error.
INVALIDPARAMETER = 'InvalidParameter'

# Invalid template name.
INVALIDPARAMETER_ARGSNOTMATCH = 'InvalidParameter.ArgsNotMatch'

# Incorrect custom COS filename.
INVALIDPARAMETER_COSCUSTOMFILENAMEERROR = 'InvalidParameter.COSCustomFileNameError'

# The canceled session does not exist.
INVALIDPARAMETER_CANCELSESSIONNOTEXIST = 'InvalidParameter.CancelSessionNotExist'

# Incorrect Tencent Cloud-hosted certificate ID.
INVALIDPARAMETER_CLOUDCRTIDERROR = 'InvalidParameter.CloudCrtIdError'

# The gifted Tencent Cloud domain name has expired.
INVALIDPARAMETER_CLOUDDOMAINISSTOP = 'InvalidParameter.CloudDomainIsStop'

# Template is in use.
INVALIDPARAMETER_CONFINUSED = 'InvalidParameter.ConfInUsed'

# Configuration not found.
INVALIDPARAMETER_CONFNOTFOUND = 'InvalidParameter.ConfNotFound'

# The certificate is in use.
INVALIDPARAMETER_CRTDATEINUSING = 'InvalidParameter.CrtDateInUsing'

# The certificate does not exist.
INVALIDPARAMETER_CRTDATENOTFOUND = 'InvalidParameter.CrtDateNotFound'

# The certificate is invalid.
INVALIDPARAMETER_CRTDATENOTLEGAL = 'InvalidParameter.CrtDateNotLegal'

# The certificate has expired.
INVALIDPARAMETER_CRTDATEOVERDUE = 'InvalidParameter.CrtDateOverdue'

# Unable to find the domain.
INVALIDPARAMETER_CRTDOMAINNOTFOUND = 'InvalidParameter.CrtDomainNotFound'

# The certificate key does not match.
INVALIDPARAMETER_CRTKEYNOTMATCH = 'InvalidParameter.CrtKeyNotMatch'

# The certificate content or private key was not provided.
INVALIDPARAMETER_CRTORKEYNOTEXIST = 'InvalidParameter.CrtOrKeyNotExist'

# The domain name already exists.
INVALIDPARAMETER_DOMAINALREADYEXIST = 'InvalidParameter.DomainAlreadyExist'

# The domain name format is incorrect. Please enter a valid one.
INVALIDPARAMETER_DOMAINFORMATERROR = 'InvalidParameter.DomainFormatError'

# This domain name is on the blocklist.
INVALIDPARAMETER_DOMAINHITBLACKLIST = 'InvalidParameter.DomainHitBlackList'

# A blocklisted domain name is used.
INVALIDPARAMETER_DOMAINISFAMOUS = 'InvalidParameter.DomainIsFamous'

# The domain name is restricted. Please submit a ticket for application to remove the restrictions.
INVALIDPARAMETER_DOMAINISLIMITED = 'InvalidParameter.DomainIsLimited'

# The domain name exceeds the length limit.
INVALIDPARAMETER_DOMAINTOOLONG = 'InvalidParameter.DomainTooLong'

# The gop values of adaptive bitrate sub-templates must exist and be equal.
INVALIDPARAMETER_GOPMUSTEQUALANDEXISTS = 'InvalidParameter.GopMustEqualAndExists'

# The number of inputs exceeds the limit.
INVALIDPARAMETER_INPUTNUMLIMITEXCEEDED = 'InvalidParameter.InputNumLimitExceeded'

# Invalid background length and width.
INVALIDPARAMETER_INVALIDBACKGROUDRESOLUTION = 'InvalidParameter.InvalidBackgroudResolution'

# invalid BackupToUrl.
INVALIDPARAMETER_INVALIDBACKUPTOURL = 'InvalidParameter.InvalidBackupToUrl'

# Invalid output bitrate.
INVALIDPARAMETER_INVALIDBITRATE = 'InvalidParameter.InvalidBitrate'

# Invalid callback URL.
INVALIDPARAMETER_INVALIDCALLBACKURL = 'InvalidParameter.InvalidCallbackUrl'

# The cropped area overflows the original image.
INVALIDPARAMETER_INVALIDCROPPARAM = 'InvalidParameter.InvalidCropParam'

# Invalid layer parameter.
INVALIDPARAMETER_INVALIDLAYERPARAM = 'InvalidParameter.InvalidLayerParam'

# Invalid input parameters for stream mixing.
INVALIDPARAMETER_INVALIDMIXINPUTPARAM = 'InvalidParameter.InvalidMixInputParam'

# Invalid output stream parameters.
INVALIDPARAMETER_INVALIDOUTPUTPARAM = 'InvalidParameter.InvalidOutputParam'

# The output stream ID is already used.
INVALIDPARAMETER_INVALIDOUTPUTSTREAMID = 'InvalidParameter.InvalidOutputStreamID'

# Invalid output type. Please check whether `OutputPram-StreamId` and `OutputType` match.
INVALIDPARAMETER_INVALIDOUTPUTTYPE = 'InvalidParameter.InvalidOutputType'

# The watermark ID was not set.
INVALIDPARAMETER_INVALIDPICTUREID = 'InvalidParameter.InvalidPictureID'

# Invalid corner radius of the rounded rectangle.
INVALIDPARAMETER_INVALIDROUNDRECTRADIUS = 'InvalidParameter.InvalidRoundRectRadius'

# Invalid source URL.
INVALIDPARAMETER_INVALIDSOURCEURL = 'InvalidParameter.InvalidSourceUrl'

# The time period of the task exceeded the limit.
INVALIDPARAMETER_INVALIDTASKTIME = 'InvalidParameter.InvalidTaskTime'

# Invalid destination URL.
INVALIDPARAMETER_INVALIDTOURL = 'InvalidParameter.InvalidToUrl'

# Incorrect `VodFileName`.
INVALIDPARAMETER_INVALIDVODFILENAME = 'InvalidParameter.InvalidVodFileName'

# Invalid watermark parameter.
INVALIDPARAMETER_INVALIDWATERMARK = 'InvalidParameter.InvalidWatermark'

# It is not allowed to add a Mini Program domain name deleted in the same month.
INVALIDPARAMETER_MPHOSTDELETE = 'InvalidParameter.MpHostDelete'

# The WeChat Mini Program plug-in is unauthorized.
INVALIDPARAMETER_MPPLUGINNOUSE = 'InvalidParameter.MpPluginNoUse'

# Other errors.
INVALIDPARAMETER_OTHERERROR = 'InvalidParameter.OtherError'

# The transcoding template already exists.
INVALIDPARAMETER_PROCESSORALREADYEXIST = 'InvalidParameter.ProcessorAlreadyExist'

# Rule not found.
INVALIDPARAMETER_RULENOTFOUND = 'InvalidParameter.RuleNotFound'

# The output stream of the same session has changed.
INVALIDPARAMETER_SESSIONOUTPUTSTREAMCHANGED = 'InvalidParameter.SessionOutputStreamChanged'

# The task does not exist.
INVALIDPARAMETER_TASKNOTEXIST = 'InvalidParameter.TaskNotExist'

# The number of tasks reached the limit.
INVALIDPARAMETER_TASKNUMMORETHANLIMIT = 'InvalidParameter.TaskNumMoreThanLimit'

# The template does not match the number of input streams.
INVALIDPARAMETER_TEMPLATENOTMATCHINPUTNUM = 'InvalidParameter.TemplateNotMatchInputNum'

# No permission to access the external URL.
INVALIDPARAMETER_TOURLNOPERMISSION = 'InvalidParameter.ToUrlNoPermission'

# Failed to resolve the domain name.
INVALIDPARAMETER_URLNOTSAFE = 'InvalidParameter.UrlNotSafe'

# Parameter value error.
INVALIDPARAMETERVALUE = 'InvalidParameterValue'

# Quota exceeded.
LIMITEXCEEDED = 'LimitExceeded'

# The current number of concurrent tasks exceeds the limit.
LIMITEXCEEDED_MAXIMUMRUNNINGTASK = 'LimitExceeded.MaximumRunningTask'

# The number of tasks created on the day exceeds the limit.
LIMITEXCEEDED_MAXIMUMTASK = 'LimitExceeded.MaximumTask'

# Reached the API rate limit.
LIMITEXCEEDED_RATELIMITEXCEEDED = 'LimitExceeded.RateLimitExceeded'

# Missing parameter error.
MISSINGPARAMETER = 'MissingParameter'

# The resource is occupied.
RESOURCEINUSE = 'ResourceInUse'

# Insufficient resources.
RESOURCEINSUFFICIENT = 'ResourceInsufficient'

# The resource does not exist.
RESOURCENOTFOUND = 'ResourceNotFound'

# The channel does not exist.
RESOURCENOTFOUND_CHANNELNOTEXIST = 'ResourceNotFound.ChannelNotExist'

# The certificate does not exist.
RESOURCENOTFOUND_CRTDATENOTFOUND = 'ResourceNotFound.CrtDateNotFound'

# No certificate was found.
RESOURCENOTFOUND_CRTDOMAINNOTFOUND = 'ResourceNotFound.CrtDomainNotFound'

# The domain name has no ICP filing.
RESOURCENOTFOUND_DOMAINNORECORD = 'ResourceNotFound.DomainNoRecord'

# The domain name does not exist or is not matched.
RESOURCENOTFOUND_DOMAINNOTEXIST = 'ResourceNotFound.DomainNotExist'

# Data is empty.
RESOURCENOTFOUND_EMPTYDATA = 'ResourceNotFound.EmptyData'

# The user is disabled.
RESOURCENOTFOUND_FORBIDSERVICE = 'ResourceNotFound.ForbidService'

# The user service is frozen.
RESOURCENOTFOUND_FREEZESERVICE = 'ResourceNotFound.FreezeService'

# The user does not support this API.
RESOURCENOTFOUND_INVALIDUSER = 'ResourceNotFound.InvalidUser'

# The playback domain name does not exist.
RESOURCENOTFOUND_PLAYDOMAINNORECORD = 'ResourceNotFound.PlayDomainNoRecord'

# The push domain name does not exist.
RESOURCENOTFOUND_PUSHDOMAINNORECORD = 'ResourceNotFound.PushDomainNoRecord'

# The account is suspended. Reopen the service before performing this operation.
RESOURCENOTFOUND_STOPSERVICE = 'ResourceNotFound.StopService'

# The `TaskId` does not exist.
RESOURCENOTFOUND_TASKID = 'ResourceNotFound.TaskId'

# The template does not exist.
RESOURCENOTFOUND_TEMPLATENOTEXISTS = 'ResourceNotFound.TemplateNotExists'

# The user proactively suspended the service.
RESOURCENOTFOUND_USERDISABLESERVICE = 'ResourceNotFound.UserDisableService'

# The CSS service has not been activated.
RESOURCENOTFOUND_USERNOTEXIST = 'ResourceNotFound.UserNotExist'

# The user does not exist.
RESOURCENOTFOUND_USERNOTFOUNT = 'ResourceNotFound.UserNotFount'

# The watermark does not exist.
RESOURCENOTFOUND_WATERMARKNOTEXIST = 'ResourceNotFound.WatermarkNotExist'

# The resource is unavailable.
RESOURCEUNAVAILABLE = 'ResourceUnavailable'

# The VOD service has not been activated.
RESOURCEUNAVAILABLE_INVALIDVODSTATUS = 'ResourceUnavailable.InvalidVodStatus'

# The stream does not exist.
RESOURCEUNAVAILABLE_STREAMNOTEXIST = 'ResourceUnavailable.StreamNotExist'

# Unauthorized operation.
UNAUTHORIZEDOPERATION = 'UnauthorizedOperation'

# Unknown parameter.
UNKNOWNPARAMETER = 'UnknownParameter'

# The operation is not supported.
UNSUPPORTEDOPERATION = 'UnsupportedOperation'

# Non-live streaming code/new console mode.
UNSUPPORTEDOPERATION_NOTLVBCODEMODE = 'UnsupportedOperation.NotLVBCodeMode'
