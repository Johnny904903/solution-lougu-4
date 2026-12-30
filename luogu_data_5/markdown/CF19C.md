# CF19C Deletion of Repeats

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF19C

## 题目描述

有一天，Bob 看到了一个字符串。该字符串包含了许多不同的字母，但这些字母都用数字来表示，并且每种字母在字符串中最多出现 10 次。Bob 不喜欢这个字符串，因为里面有“重复段”：长度为 $x$ 的重复段是指一个长度为 $2x$ 的子串，其前一半和后一半字符一一对应完全相同。Bob 决定删掉所有的重复段。他的操作方式如下：只要仍有重复段存在，Bob 就选择最短的重复段；如果有多个最短的，他选择最左边的一个，然后删除这个重复段的左半部分及其左边的所有内容。

给定 Bob 看到的字符串，请你找出在按照上述规则删除所有重复段后，字符串会变成什么样子。

## 输入格式

第一行包含一个整数 $n$（$1 \leq n \leq 10^5$），表示字符串的长度。  
第二行包含 $n$ 个用空格分隔的整数，每个整数在 $0$ 到 $10^9$ 之间，表示字符串中的字母。保证每种字母在字符串中最多出现 10 次。

## 输出格式

第一行输出经过删除操作后剩余字符串的长度。  
第二行输出剩余字符串中的所有字母（数字），用空格隔开。

## 样例

### 样例输入 #1

```text
6
1 2 3 1 2 3
```

### 样例输出 #1

```text
3
1 2 3 
```

### 样例输入 #2

```text
7
4 5 6 5 6 7 7
```

### 样例输出 #2

```text
1
7 
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解 CF19C 【Deletion of Repeats】

- 作者：jdsb（UID 72043）
- 发布时间：2020-07-21 21:52
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/n5htm5qe

## 题意
给定一个长度为$n$的数列（其实是字符串），其中的每个数字表示一个字母要进行若干次删除操作，每次把字符串中的相邻连续子串形如 $XX$ 删除前一个 $X$ 及其前面的所有字符。

## 分析
我们可以从小到大枚举长度为 $L$ 的子串，然后用哈希加二分来判断相邻的子串是否相同，如果相同，则将前一个子串以及前面的所有部分删除。这个做法时间复杂度为 $O(N^2 log N)$，显然是会超时。我们来考虑另一种操作，每隔 $L$ 设置一个观察点，对相邻的两个观察点，分别以这两个点为起点和终点求一遍最长公共前缀(LCP)与最长公共后缀(LCS)，设前一个观察点的位置为 $x$，如果这最长公共前缀和最长公共后缀加起来大于等于当前的长度 $L$，则说明 $x-LCP+1$ 到 $x-LCP+L+1$ 为我们所要求的前一个 $X$。我就配个图来简单证明一下。
![](https://cdn.luogu.com.cn/upload/image_hosting/otmhh9id.png)

红点为观察点，橙线表示LCP，绿线表示LCS，则可以发现前一段橙线加绿线和后一段橙线加绿线是完全相同的，所以以两条橙线的左端点为起始点的子串只要不超过这个长度也是相同的，而 $lCP+LCS≥L$，所以也就存在两个连续子串的长度是相同的。

根据上面的证明，我们就可以在 $\dfrac{|S|}{L}log L$ 的时间内求出相邻的相同子串，而删除操作因为是这之前的字符都要删除，所以我们就可以用一个指针来指向当前没被删除的位置，然后移动指针即可。因为枚举观察点的时间复杂度为调和级数求和是 $O(NlogN)$，而用哈希求LCP和LCS为 $O(logN)$，所以总的时间复杂度为 $O(NlogN *logN)=O(N{log}^2N)$。

一些细节在代码里有讲。

## 代码
```cpp
#include<bits/stdc++.h>
#define fre(x) freopen(#x".in","r",stdin);freopen(#x".out","w",stdout)
using namespace std;
#define ll long long
const int N=1e5+5,p=1e5+7,mod=1e9+7;
int n;
ll Hash[N],bit[N];
int get(int l,int r)
{
	return ((Hash[r]-Hash[l-1]*bit[r-l+1])%mod+mod)%mod;
}
int b[N],a[N];
void init()
{
	bit[0]=1;
	for(int i=1;i<=n;i++)
	{
		Hash[i]=(Hash[i-1]*p+a[i])%mod;
		bit[i]=bit[i-1]*p%mod;
	}
}
//二分加最长公共前缀和最长公共后缀 
int LCP(int x,int y)
{
	int l=0,r=y-x;
	while(l<r)
	{
		int mid=(l+r+1)>>1;
		if(get(x-mid+1,x)==get(y-mid+1,y)) l=mid;
		else r=mid-1;
	}
	return l;
}
int LCS(int x,int y)
{
	int l=0,r=n-y+1;
	while(l<r)
	{
		int mid=(l+r+1)>>1;
		if(get(x,x+mid-1)==get(y,y+mid-1)) l=mid;
		else r=mid-1;
	}
	return l;
}
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	init();//初始化处理哈希 
	int first=1;//指向没被删除的字符串位置 
	for(int l=1;l<=n;l++)
	{
		int j=l+first-1,k=2*l+first-1;
		if(k>n) break;
		while(k<=n)
		{
			int lcp=LCP(j,k),lcs=LCS(j,k);
			if(lcp+lcs>l)
				first=max(first,k-lcp+1);
			j+=l;k+=l;
		}
	}
	printf("%d\n",n-first+1);//最后要减去之前被删除的部分 
	for(int i=first;i<=n;i++) printf("%d ",a[i]);
	return 0;
}
```

---

### 题解 2：题解 CF19C 【Deletion of Repeats】

- 作者：#SUSPENDED#（UID 67896）
- 发布时间：2018-12-27 21:07
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hdb038yh

本蒟蒻来水一发题解

题目中“字母”的范围是0-1e9，而n<=1e5，因此，先对“字符串”进行离散化

因为每个字母出现的次数不超过10次，所以我们开1e5个vector记录每个“字母”出现的位置，如果有2个字符串是重复的，那么他们的第一个字母一定相同。枚举每个字母，以及重复字符串的两个开始位置，使用**哈希**###### 来判断是否相等。

时间复杂度：枚举字符1e5，枚举两个位置10*10=100,哈希判相等1总共1e7

注意:长度小的会被先删掉，然后就不会跟后面重复

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=100005;
const int P=20040911;
int a[N],h[N],p[N],rmp[N],n,cnt,ans;
vector<int>v[N];
vector<pair<int,int>>del;
map<int,int>mp; 
bool same(int x,int y)
{
	int xe=y-1,ye=2*y-x-1;
	if(ye>n)
		return false;
	int hx=h[xe]-h[x-1]*p[y-x],hy=h[ye]-h[y-1]*p[y-x];	
	return hx==hy;		
}
int main()
{
	p[0]=1;
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
	{
		int x;
		scanf("%d",&x);
		if(mp.find(x)!=mp.end())
			a[i]=mp[x];
		else
		{
			mp[x]=++cnt;
			a[i]=cnt;
			rmp[cnt]=x;
		}
		p[i]=p[i-1]*P;
		v[a[i]].push_back(i);
		h[i]=h[i-1]*P+a[i];
	} 
	for(int i=1;i<=cnt;i++)
		for(int j=0;j<v[i].size();j++)
			for(int k=j+1;k<v[i].size();k++)
				if(same(v[i][j],v[i][k]))
					del.push_back(make_pair(v[i][k]-v[i][j],v[i][j]));
	sort(del.begin(),del.end());
	for(int i=0;i<del.size();i++)
		if(del[i].second>ans)
			ans=del[i].second+del[i].first-1;
	printf("%d\n",n-ans);
	for(int i=ans+1;i<=n;i++)
		printf("%d ",rmp[a[i]]);
	printf("\n");
	return 0;
}

```

---

### 题解 3：CF19C

- 作者：__stick（UID 571229）
- 发布时间：2022-08-09 18:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/n7royk34

# 题意

首先题目非常的复杂，简化一下就是每次找到最靠左且长度最短的可以从中间分成两个相同部分的子串，删除它的前半部分**及以前的部分**问最后会剩下什么。


# 分析

首先，题目一个不太寻常的限制很快就能引起注意，每个字符出现次数不超过 $10$ ，这是个常数，可以忽略的那种，这样也就启示我们枚举每一个出现过的的字符，然后枚举他所有出现过的位置，因为一个子串要想从中间分开，这所分开的两部分的首字母肯定是相同的，这样就让我们大大减小了枚举量，这样最多只会枚举 $O(10n)$ 对子串，这时我们在一个可接受的时间内求出它们后面的位置是否相等即可。

这很容易使用 hash 做到 $O(1)$ 复杂度，假设枚举到位置 $i,j(i<j)$  则我们要判断的就是 $s[i \cdots j-1]$ 是否等于 $s[j\cdots j+j-i]$ ，把这两个子串的hash值提取出来作比较即可。鉴于CF卡 hash 的优良传统，要不就老老实实双模数 hash 要么就另寻他法。其实这玩意也等价于两个后缀 $i,j$ 的 lcp 长度大于等于 $j-i$ ，这玩意可以用后缀数组+rmq 做到 $O(1)$ 询问，于是将所有找到的串拎出来按题目要求排个序，模拟一下删除的操作即可。

# 代码

用的后缀数组，具体如何用后缀数组求 lcp就不证明了，结论是 ：
$$\operatorname{lcp}(s[i\cdots n],s[j\cdots n])=\min_{k=rk[i]+1}^{rk[j]}\{height[k]\}$$

```cpp
#include<iostream>
#include<cstring>
#include<algorithm>
#include<cstdio>
#include<vector>
#include<set>
#include<map>
#include<queue>
#include<bits/stdc++.h>
using namespace std;
template<typename T>
inline void cmax(T& a,const T& b){a<b?a=b:0;}
template<typename T>
inline void cmin(T& a,const T& b){b<a?a=b:0;}
typedef long long ll;
typedef pair<ll,ll> pii;
typedef unsigned long long ull;
typedef unsigned int ui;
typedef vector<int> vi;
typedef vector<vector<int> > vii;
#define X first
#define Y second
#define mp make_pair
const int mod=998244353;
const int MAXN=1e5+10;
int id[MAXN];
int cnt[MAXN],x[MAXN],y[MAXN];
int a[MAXN];
int sa[MAXN];
void get_sa(int n,int m)
{
	for(int i=1;i<=n;i++)cnt[x[i]=a[i]]++;
	for(int i=1;i<=m;i++)cnt[i]+=cnt[i-1];
	for(int i=n;i;i--)sa[cnt[x[i]]--]=i;
	for(int k=1;k<=n;k<<=1)
	{
		int p=0; 
		for(int i=n-k+1;i<=n;i++)y[++p]=i;
		for(int i=1;i<=n;i++)if(sa[i]>k)y[++p]=sa[i]-k;
		for(int i=1;i<=m;i++)cnt[i]=0;
		for(int i=1;i<=n;i++)cnt[x[i]]++;
		for(int i=1;i<=m;i++)cnt[i]+=cnt[i-1];
		for(int i=n;i;i--)sa[cnt[x[y[i]]]--]=y[i],y[i]=0;
		swap(x,y);
		p=x[sa[1]]=1;
		for(int i=2;i<=n;i++)x[sa[i]]=(y[sa[i]]==y[sa[i-1]]&&y[sa[i]+k]==y[sa[i-1]+k])?p:++p;
		if(p==n)break;
		m=p;
	}
}
int rk[MAXN],hi[MAXN];
void get_hi(int n)
{
	for(int i=1;i<=n;i++)rk[sa[i]]=i;
	for(int i=1,k=0;i<=n;i++)
	{
		if(rk[i]==1)continue;
		if(k)k--;int j=sa[rk[i]-1];
		while(i+k<=n&&j+k<=n&&a[i+k]==a[j+k])k++;
		hi[rk[i]]=k;
	}
}
int F[MAXN][24];
inline int lcp(int l,int r)
{
	l=rk[l],r=rk[r];
	if(l>r)swap(l,r);
	l++;
	int k=log2(r-l+1);
	return min(F[l][k],F[r-(1<<k)+1][k]);
}
int main()
{
	ios_base::sync_with_stdio(0),cin.tie(0),cout.tie(0);cout<<fixed<<setprecision(20);
	int n;cin>>n;
	int tt=0;
	unordered_map<int,int>mp(n<<1|1);
	auto lsh=[&](int& x)
	{
		if(mp.count(x))
		{
			x=mp[x];
		}	
		else
		{
			id[++tt]=x;
			mp[x]=tt,x=tt;
		}
	};
	vii v(n+1);
	for(int i=1;i<=n;i++)cin>>a[i],lsh(a[i]),v[a[i]].push_back(i);
	get_sa(n,n);
	get_hi(n);
	for(int i=1;i<=n;i++)F[i][0]=hi[i];
	for(int j=1;1<<j<n;j++)
		for(int i=1;i<=n;i++)
			F[i][j]=min(F[i][j-1],F[i+(1<<(j-1))][j-1]);
	vector<pii>res;
	for(int i=1;i<=tt;i++)
	{
		for(int j=0;j<v[i].size();j++)
			for(int k=j+1;k<v[i].size();k++)
			{
				int x=v[i][j],y=v[i][k];
				if(lcp(x,y)>=y-x) res.push_back({y-x,x});
			}
	}	
	sort(res.begin(),res.end());
	int ans=1;
	for(pii p:res)if(p.Y>=ans)ans=p.X+p.Y;
	cout<<n-ans+1<<'\n';
	for(int i=ans;i<=n;i++)cout<<id[a[i]]<<' ';
	return 0;
}
```

---

### 题解 4：CF19C Deletion of Repeats 题解

- 作者：yyrwlj（UID 965685）
- 发布时间：2025-08-07 09:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k653kuuc

应该是最简单的做法。

模拟题目描述，从左往右枚举左端点，然后找重复。

容易发现重复的两半开头必须相同，直接枚举后面的和左端点相同的位置作为重复后面一半的开头，使用字符串哈希 check 一下两半是否完全相同。

如果相同就直接更新当前被删的前缀最大值，然后结束循环，后面遇到被删除的左端点就跳过即可。

```cpp
#include <bits/stdc++.h>
#define lowbit(o) o & -o
#define pb push_back
#define x first
#define y second
using namespace std;
typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;
const int N = 100005, P = 133331;
const int mod = 1e9 + 7;
const int inf = 0x3f3f3f3f;
const LL INF = 2e18;
int a[N], tmp[N], n;
ULL p[N], h[N];
vector<int> pos[N];
ULL gethash(int l,int r)
{
	return h[r] - h[l - 1] * p[r - l + 1];
}
void work()
{
	cin >> n;
	for (int i=1;i<=n;i++)
		cin >> a[i], tmp[i] = a[i];
	sort(tmp + 1, tmp + n + 1);
	for (int i=1;i<=n;i++)
		a[i] = lower_bound(tmp + 1, tmp + n + 1, a[i]) - tmp, pos[a[i]].pb(i);
	p[0] = 1;
	for (int i=1;i<=n;i++)
	{
		p[i] = p[i - 1] * P;
		h[i] = h[i - 1] * P + a[i];
	}
	int mx = 0;
	for (int i=1;i<=n;i++)
	{
		if (mx >= i)
			continue;
		for (int j : pos[a[i]])
		{
			if (j <= i)
				continue;
			int len = j - i;
			if (j + len - 1 > n)
				break;
			if (gethash(i, j - 1) == gethash(j, j + len - 1))
			{
				mx = max(mx, j - 1);
				break;
			}
		}
	}
	cout << n - mx << '\n';
	for (int i=mx+1;i<=n;i++)
		cout << tmp[a[i]] << ' ';
}
signed main()
{
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    int _T = 1;
    //cin >> _T;
    while (_T--)
    	work();
    return 0;
}
```

---

### 题解 5：CF19C 解题报告（杂题选做）

- 作者：Hoks（UID 551100）
- 发布时间：2024-05-18 16:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2eytktjc

## 前言
duel 到的，也是没想到学 SA 也一段时间了，第一次切用上关键点调和级数是在这。

摘自 [杂题选做](https://www.luogu.com.cn/training/499842)。
## 思路分析
题目条件中有**每个字母最多出现10次**，所以可以存下每个字母重复出现的位置枚举做。

复杂度是 $O(nm^2)$ 的，其中 $m$ 为一个字母最多出现的次数。

但其实还有一种 $O(n\log^2 n)$ 的做法，如果使用 SA 的话可以达到 $O(n\log n)$。

因为题目要求是找到两个最短相同的字符串，所以很自然的想到枚举长度 $len$。

接着找直接暴力枚举一遍，hash+二分，复杂度 $O(n^2\log n)$。

接着考虑来优化这个暴力枚举的过程。

考虑类似于 SA 的做法，也就是[优秀的拆分](https://www.luogu.com.cn/problem/P1117)中的做法。

每隔长度 $len$ 设置一个关键点。

对于两个相邻关键点 $x,y$，求一遍 LCS 和 LCP。

也就相当于是以 $x,y$ 为断点一起像左/右扩展。

只需这个扩展的总长度大于 $len$ 即是匹配上了。

实现也就非常简单了，$O(n\log^2n)$。
## 代码
```cpp
#include<bits/stdc++.h>
#define mid ((l+r)>>1)
#define int unsigned long long
using namespace std;
const int N=1e5+10,V=1e5,INF=0x3f3f3f3f3f3f3f3f,mod=998244353,p=1145141;
int n,l=1,op[N],h[N],a[N];
namespace Fast_IO
{
    static char buf[1000000],*paa=buf,*pd=buf,out[10000000];int length=0;
    #define getchar() paa==pd&&(pd=(paa=buf)+fread(buf,1,1000000,stdin),paa==pd)?EOF:*paa++
    inline int read()
    {
        int x(0),t(1);char fc(getchar());
        while(!isdigit(fc)){if(fc=='-') t=-1;fc=getchar();}
        while(isdigit(fc)) x=(x<<1)+(x<<3)+(fc^48),fc=getchar();
        return x*t;
    }
    inline void flush(){fwrite(out,1,length,stdout);length=0;}
    inline void put(char c){if(length==9999999) flush();out[length++]=c;}
    inline void put(string s){for(char c:s) put(c);}
    inline void print(int x)
    {
        if(x<0) put('-'),x=-x;
        if(x>9) print(x/10);
        put(x%10+'0');
    }
    inline bool chk(char c) { return !(c>='a'&&c<='z'||c>='A'&&c<='Z'||c>='0'&&c<='9'); }
    inline bool ck(char c) { return c!='\n'&&c!='\r'&&c!=-1&&c!=' '; }
    inline void rd(char s[],int&n)
    {
        s[++n]=getchar();
        while(chk(s[n])) s[n]=getchar();
        while(ck(s[n])) s[++n]=getchar();
        n--;
    }
}
using namespace Fast_IO;
inline int get(int l,int r){return h[r]-h[l-1]*op[r-l+1];}
inline int LCP(int x,int y)
{
    int l=1,r=y-x,res=0;
    while(l<=r)
        if(get(x-mid+1,x)==get(y-mid+1,y)) res=mid,l=mid+1;
        else r=mid-1;
    return res;
}
inline int LCS(int x,int y)
{
    int l=1,r=n-y+1,res=0;
    while(l<=r)
        if(get(x,x+mid-1)==get(y,y+mid-1)) res=mid,l=mid+1;
        else r=mid-1;
    return res;
}
signed main()
{
    n=read();for(int i=op[0]=1;i<=n;i++) op[i]=op[i-1]*p,h[i]=h[i-1]*p+(a[i]=read());
    for(int len=1,L,R;len<=n;len++)
    {
        L=len+l-1,R=2*len+l-1;if(R>n) break;
        while(R<=n)
        {
            int lcp=LCP(L,R),lcs=LCS(L,R);
            if(lcp+lcs>len) l=max(l,R-lcp+1);
            L+=len;R+=len;
        }
    }
    print(n-l+1);put('\n');
    for(int i=l;i<=n;i++) print(a[i]),put(' ');
    genshin:;flush();return 0;
}
```

---

### 题解 6：CF19C 题解

- 作者：_edge_（UID 208653）
- 发布时间：2021-08-10 15:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/znism68b

这题目还是挺有意思的。

首先是题目，题目大概就是让你删除从左到右并重复的子串的左半部分，什么意思呢，就是比如对于 `6 1 5 5 1 5 5`，`1 5 5 1 5 5 ` 这边是一个重复的子串，但是题目仅仅要求删除前半段重复的，以及左边的所有部分，也就是说 `6 1 5 5` 都要被删除。

这种题目其实很容易想到方法，考虑到每一个数字出现次数不会超过 $10$，我们可以枚举第一个数字来确定要删除的一个子串，那么我们找到之后可以用 hash 轻松的判断是否重复。

想到这里题目已经解决了一半了，但是还存在很棘手的一个问题，就是说它一开始删的是长度小的，从左到右的，也就是说存在一些情况它重复的可能会交叉，~~(虽然说我没找到小数据反例，但我的的确确是 WA 了)~~。

那么这种情况下考虑前一个区间删除，如果说当前区间左端点在那个区间下，直接不考虑。

注意这边还要排个序，不然不是有序的了。

~~虽然说我自己试了一下，不排序也能 A，我也不知道为什么。~~

另外，这题目 hash 模数好像没有特意地卡。。。

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#define int long long
using namespace std;
const int INF=1e5+5;
const int Mod=1e9+7;
const int base=233;
int n,tot,a[INF],ax[INF],num[INF][15],kk[INF],ba[INF],hash1[INF],tota;
struct _node_data {
        int len,id;
} aa[INF<<4];
bool gethash(int l,int r) {
        // cout<<r<<" "<<l<<"\n";
        int len=r-l; int ll=l,rr=l+len-1;
        int xx=hash1[rr]-hash1[ll-1]*ba[rr-ll+1]%Mod+Mod; xx%=Mod;
        // cout<<rr<<" "<<ll<<"\n";
        ll=r,rr=r+len-1;
        int yy=hash1[rr]-hash1[ll-1]*ba[rr-ll+1]%Mod+Mod; yy%=Mod;
        // cout<<l<<" "<<r<<" "<<xx<<" "<<yy<<"\n";
        return xx==yy;
}
bool cmp(_node_data xx,_node_data yy) {
        if (xx.len!=yy.len) return xx.len<yy.len;
        else return xx.id<yy.id;
}
signed main()
{
        scanf("%lld",&n);
        for (int i=1; i<=n; i++)
                scanf("%lld",&a[i]),ax[i]=a[i];
        sort(ax+1,ax+1+n);
        tot=unique(ax+1,ax+1+n)-ax-1;
        for (int i=1; i<=n; i++) {
                a[i]=lower_bound(ax+1,ax+1+tot,a[i])-ax;
                num[a[i]][++kk[a[i]]]=i;
        }
        ba[0]=1; for (int i=1; i<=n; i++) ba[i]=ba[i-1]*base%Mod;
        for (int i=1; i<=n; i++)
                hash1[i]=(hash1[i-1]*base%Mod+a[i])%Mod;
        for (int i=1; i<=tot; i++)
                for (int j=1; j<=kk[i]; j++)
                        for (int k=j+1; k<=kk[i]; k++)
                                if (gethash(num[i][j],num[i][k]))
                                        aa[++tota].len=num[i][k]-num[i][j]+1,aa[tota].id=num[i][j];
        sort(aa+1,aa+1+tota,cmp);
        int ans=0;
        for (int i=1; i<=tota; i++)
                if (aa[i].id>ans)
                        ans=aa[i].id+aa[i].len-2;
        cout<<n-ans<<"\n";
        for (int i=ans+1; i<=n; i++)
                cout<<ax[a[i]]<<" ";
        return 0;
}

```

如果还有不懂的可以来私聊我哦！！！

---

### 题解 7：题解：CF19C

- 作者：Echo_10010（UID 1548213）
- 发布时间：2026-08-15 20:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vs2mit8f

[CF19C Deletion of Repeats](https://www.luogu.com.cn/problem/CF19C)

---****

**分析**

一个长度为 $2x$ 的重复段，其前一半与后一半对应位置完全相同，因此两半的第一个字符必然相同。  
由于每种字符最多出现 $10$ 次，对于任意位置 $i$，能作为其右半起点的同字符位置最多只有 $9$ 个，因此可以直接枚举。

**重复段判断**

预处理字符串哈希（双哈希降低冲突）。  
对于每个位置 $i$，枚举它后面所有与其字符相同的位置 $j$。  
判断区间 $[i, j-1]$ 与 $[j, 2j-i-1]$ 是否完全相同。

因为 $j$ 越靠左，重复段长度 $2(j-i)$ 越短，所以第一个满足条件的位置 $j$ 就是以 $i$ 为左端点的最短重复段。若不存在这样的 $j$，则位置 $i$ 不会作为重复段左端点。

**后缀最优与跳转位置**

每次操作删除的是全局最短且最靠左的重复段，并删除其左半部分及其左边所有内容。  
删除后剩余字符串的左端会直接变为该重复段的右半起点。

因此可以从右往左扫描，维护每个后缀内的最优重复段信息：

- 最短重复段长度
- 删除后应跳到的右半起点

对于当前位置 $i$，如果它形成的重复段长度小于等于当前后缀记录的最短长度，则更新记录。  
这样，每个位置 $i$ 就存储了从 $i$ 开始的后缀中第一个会被删除的重复段信息。

**最终模拟**

从位置 $1$ 开始，如果当前位置 $i$ 存在需要删除的重复段，则跳到其右半起点 $j$；否则结束。  
最后剩余字符串就是从当前起点到原串末尾的部分。

**复杂度分析**

因值域较大因而离散化，单次查询复杂度为 $O(\log n)$，因而总复杂度为 $O(n\log n)$。

**AC code**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define fi first 
#define se second
#define ll long long
#define ull unsigned long long
const int N=2e5+10,mod1 =1e9+7;
ll n,k;
map<ll,ll>m;
ll z[N],w[N][11],rk[N],f[N];
ull h[N],c[N];
ll h1[N],c1[N];
pair<ll,ll>e[N];
bool check(ll l1,ll r1,ll l2,ll r2)
{
    if(r2>n)return 0;
    if(h[r2]-h[l2-1]*c[r2-l2+1]==h[r1]-h[l1-1]*c[r1-l1+1])
    {
        return 1;
    }
    return 0;
}
bool check1(ll l1,ll r1,ll l2,ll r2)
{
    if(r2>n)return 0;
    ll x1=((h1[r2]-h1[l2-1]*c1[r2-l2+1])%mod1+mod1)%mod1;
    ll x2=((h1[r1]-h1[l1-1]*c1[r1-l1+1])%mod1+mod1)%mod1;
    if(x1==x2)
    {
        return 1;
    }
    return 0;
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n;
    c[0]=1;
    c1[0]=1;
    ll base=13331;
    for(int i=1;i<=n;i++)
    {
        cin>>z[i];
        e[i]={1e10,0};
        c[i]=c[i-1]*base;
        c1[i]=(c1[i-1]*base)%mod1;
    }
    e[n+1]={1e10,0};
    for(int i=1;i<=n;i++)
    {
        if(m[z[i]]==0)
        {
            m[z[i]]=++k;
        }
        ll x1=m[z[i]];
        w[x1][++rk[x1]]=i;
        f[i]=rk[x1];
        h[i]=h[i-1]*base+x1;
        h1[i]=(h1[i-1]*base+x1)%mod1;
    }
    for(int i=n;i>=1;i--)
    {
        ll x1=m[z[i]];
        e[i]=e[i+1];
        pair<ll,ll>e1={1e10,i+1};
        if(f[i]!=rk[x1])
        {
            for(int j=f[i]+1;j<=rk[x1];j++)
            {
                if(check(i,w[x1][j]-1,w[x1][j],w[x1][j]+w[x1][j]-1-i)&&check1(i,w[x1][j]-1,w[x1][j],w[x1][j]+w[x1][j]-1-i))
                {
                    e1={w[x1][j]-1-i+1,w[x1][j]};
                    break;
                }
            }
            if(e[i].fi>=e1.fi)
            {
                e[i]=e1;
            }
        }
    }
    ll x=1;
    while(1)
    {
        if(e[x].fi!=1e10)
        {
            x=e[x].se;
        }
        else break;
    }
    cout<<n-x+1<<endl;
    for(int i=x;i<=n;i++)
    {
        cout<<z[i];
        if(i!=n)cout<<" ";
        else cout<<endl;
    }
    return 0;
}
```

---

