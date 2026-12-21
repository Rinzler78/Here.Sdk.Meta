from pathlib import Path
from tempfile import mkdtemp
import hashlib, json, os, pathlib, shutil, subprocess, zipfile
root=Path(mkdtemp(prefix='here-p1-transport-'))
print('ROOT',root,flush=True)
feed=root/'feed'; feed.mkdir()
cache=root/'vendor-cache'/'explore'/'0.0.1'; cache.mkdir(parents=True)
archive=cache/'mock-sdk.zip'
with zipfile.ZipFile(archive,'w') as z: z.writestr('mock-native-resource.bin',b'synthetic native payload, not a HERE artifact')
original=archive.read_bytes(); digest=hashlib.sha256(original).hexdigest().upper()
(root/'global.json').write_text(json.dumps({'sdk':{'version':'10.0.403','rollForward':'disable'}}))
(root/'NuGet.Config').write_text(f'<configuration><packageSources><clear/><add key="local-only" value="{feed}"/></packageSources></configuration>')
(root/'Directory.Build.props').write_text('<Project><PropertyGroup><TargetFramework>net10.0</TargetFramework><NuGetAudit>false</NuGetAudit><RestoreIgnoreFailedSources>false</RestoreIgnoreFailedSources></PropertyGroup></Project>')
env=os.environ.copy(); env.update({'DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1','DOTNET_NOLOGO':'1','NUGET_PACKAGES':str(root/'nuget-cache'),'DOTNET_CLI_HOME':str(root/'cli-home'),'MockSdkCacheRoot':str(root/'vendor-cache')})
def write(path,content):
 p=root/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content)
def run(label,args,ok=True,expected=None):
 print('\n--',label,flush=True)
 p=subprocess.run(['dotnet',*args],cwd=root,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 log=root/(label.replace(' ','-')+'.log'); log.write_text(p.stdout)
 print(p.stdout.strip(),flush=True)
 print('exit:',p.returncode,flush=True)
 assert (p.returncode==0)==ok,(label,p.returncode)
 if expected: assert expected in p.stdout,(label,expected)
 return p.stdout
write('Transport/Transport.csproj','''<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><PackageId>Canary.Transport</PackageId><Version>1.0.0</Version><IncludeBuildOutput>false</IncludeBuildOutput><SuppressDependenciesWhenPacking>true</SuppressDependenciesWhenPacking></PropertyGroup><ItemGroup><None Include="Canary.Transport.targets" Pack="true" PackagePath="buildTransitive/" /></ItemGroup></Project>''')
write('Transport/Canary.Transport.targets',f'''<Project>
  <PropertyGroup>
    <MockSdkArchive>$(MockSdkCacheRoot)/explore/0.0.1/mock-sdk.zip</MockSdkArchive>
    <MockSdkExpectedHash>{digest}</MockSdkExpectedHash>
  </PropertyGroup>
  <Target Name="CanaryVerifyMockSdk" BeforeTargets="PrepareForBuild">
    <Error Condition="'$(MockSdkCacheRoot)' == '' or !Exists('$(MockSdkArchive)')" Code="CANARY001" Text="Pinned mock SDK cache archive missing." />
    <GetFileHash Files="$(MockSdkArchive)" Algorithm="SHA256"><Output TaskParameter="Items" ItemName="_CanaryHashedArchive" /></GetFileHash>
    <Error Condition="'%(_CanaryHashedArchive.FileHash)' != '$(MockSdkExpectedHash)'" Code="CANARY002" Text="Pinned mock SDK archive checksum mismatch." />
    <Message Importance="high" Text="Canary transport verified pinned archive for $(MSBuildProjectName)" />
  </Target>
  <Target Name="CanaryCopyMockSdk" AfterTargets="Build" Condition="'$(OutputType)' == 'Exe'" DependsOnTargets="CanaryVerifyMockSdk">
    <Copy SourceFiles="$(MockSdkArchive)" DestinationFolder="$(TargetDir)vendor" SkipUnchangedFiles="true" />
  </Target>
</Project>''')
write('Bridge/Bridge.csproj','''<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><PackageId>Canary.Bridge</PackageId><Version>1.0.0</Version></PropertyGroup><ItemGroup><PackageReference Include="Canary.Transport" Version="1.0.0" /></ItemGroup></Project>''')
write('Bridge/Marker.cs','namespace Canary.Bridge; public class Marker { }')
for name,dep in (('Direct','Canary.Transport'),('Indirect','Canary.Bridge')):
 write(f'{name}/{name}.csproj',f'''<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType></PropertyGroup><ItemGroup><PackageReference Include="{dep}" Version="1.0.0" /></ItemGroup></Project>''')
 write(f'{name}/Program.cs','System.Console.WriteLine("canary-app");')
run('sdk-version',['--version'])
run('transport-restore',['restore','Transport/Transport.csproj','--configfile',str(root/'NuGet.Config')])
run('transport-pack',['pack','Transport/Transport.csproj','--no-restore','-o',str(feed)])
package=feed/'Canary.Transport.1.0.0.nupkg'; assert package.exists()
with zipfile.ZipFile(package) as z:
 print('TRANSPORT PACKAGE ENTRIES:',z.namelist(),flush=True)
 assert 'buildTransitive/Canary.Transport.targets' in z.namelist()
 assert not any(n.endswith(('.zip','.bin','.aar','.xcframework','.dll')) for n in z.namelist())
 assert original not in package.read_bytes()
run('bridge-restore',['restore','Bridge/Bridge.csproj','--configfile',str(root/'NuGet.Config')])
run('bridge-pack',['pack','Bridge/Bridge.csproj','--no-restore','-o',str(feed)])
with zipfile.ZipFile(feed/'Canary.Bridge.1.0.0.nupkg') as z:
 print('BRIDGE PACKAGE ENTRIES:',z.namelist(),flush=True)
 nuspec=z.read('Canary.Bridge.nuspec').decode(); assert 'Canary.Transport' in nuspec
 assert not any(n.endswith(('.zip','.bin','.aar','.xcframework')) for n in z.namelist())
for name in ('Direct','Indirect'):
 run(f'{name}-restore',['restore',f'{name}/{name}.csproj','--configfile',str(root/'NuGet.Config')])
 refs=json.loads((root/name/'obj/project.assets.json').read_text())
 assert 'Canary.Transport/1.0.0' in refs['libraries']
 if name=='Indirect': assert 'Canary.Bridge/1.0.0' in refs['libraries']
 run(f'{name}-warm-build',['build',f'{name}/{name}.csproj','--no-restore'],expected=f'Canary transport verified pinned archive for {name}')
 out=root/name/'bin/Debug/net10.0/vendor/mock-sdk.zip'; assert out.read_bytes()==original
 print(f'{name} output SHA256:',hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)
# Remove cache; stale successful output does not cause a false pass.
archive.unlink()
run('Direct-cold-missing',['build','Direct/Direct.csproj','--no-restore'],ok=False,expected='CANARY001')
archive.write_bytes(b'wrong mock artifact')
run('Indirect-corrupt',['build','Indirect/Indirect.csproj','--no-restore'],ok=False,expected='CANARY002')
archive.write_bytes(original)
run('Indirect-recovered',['build','Indirect/Indirect.csproj','--no-restore'],expected='Canary transport verified pinned archive for Indirect')
print('PASS: all assertions; local-only package feeds; mock archive SHA256',digest,flush=True)
