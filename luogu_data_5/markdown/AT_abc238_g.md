# AT_abc238_g [ABC238G] Cubic?

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc238_g

## 题目描述

给定一个长度为 $N$ 的数列 $A$，请回答以下 $Q$ 个问题。

- 第 $i$ 个问题给出整数 $L_i, R_i$。请判断 $A_{L_i} \times A_{L_i+1} \times \dots \times A_{R_i}$ 是否为立方数。

这里，正整数 $x$ 是立方数，指存在某个正整数 $y$ 使得 $x = y^3$。

## 输入格式

输入以以下格式从标准输入给出。

> $N$ $Q$ $A_1$ $A_2$ $\dots$ $A_N$ $L_1$ $R_1$ $L_2$ $R_2$ $\vdots$ $L_Q$ $R_Q$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行输出第 $i$ 个问题的答案：如果 $A_{L_i} \times A_{L_i+1} \times \dots \times A_{R_i}$ 是立方数，输出 `Yes`，否则输出 `No`。  
判题时不区分英文字母大小写，均可接受。

## 样例

### 样例输入 #1

```text
8 5
7 49 30 1 15 8 6 10
1 2
2 3
4 4
5 8
3 8
```

### 样例输出 #1

```text
Yes
No
Yes
No
Yes
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \leq N, Q \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^6$
- $1 \leq L_i \leq R_i \leq N$

### 样例解释 1

- 对于第 1 个问题，$7 \times 49 = 343$ 是立方数。
- 对于第 2 个问题，$49 \times 30 = 1470$ 不是立方数。
- 对于第 3 个问题，$1$ 是立方数。
- 对于第 4 个问题，$15 \times 8 \times 6 \times 10 = 7200$ 不是立方数。
- 对于第 5 个问题，$30 \times 1 \times 15 \times 8 \times 6 \times 10 = 216000$ 是立方数。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：【题解】ABC238G 哈希 随机化

- 作者：ღꦿ࿐（UID 161697）
- 发布时间：2023-11-21 19:34
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/he37s1hv

怎么全是莫队。来介绍一下官方做法。

考虑将数分解质因数后问题变成每个数有若干质因子，查询区间内每个质因子数量之和是否为三的倍数。

查询是否所有数的出现次数都为 $k$ 的倍数的一个套路，如下：

给每个数随机赋权值值 $c_i\in[0,k)$，那么 $S$ 中所有数出现次数都是 $k$ 倍数的必要**不充分**条件就是 $\sum_{u\in S}c_u$ 也是 $k$ 的倍数。

使用哈希的思想，随机 $B$ 组这样的 $\{c_i\}$，我们认为同时满足了这些必要**不充分**条件就是必要充分的。

考虑正确率，存在一个数出现次数不是 $k$ 的倍数且总和是 $k$ 的倍数的情况的概率可以近似认为一个随机的值恰好为 $k$ 倍数的概率，近似为 $\frac 1 k$，要达到 $1-\epsilon$ 的正确率只需要做 $-\log \epsilon$ 次即可。

直接维护 $B$ 个前缀和，复杂度瓶颈在因数分解。

---

### 题解 2：[ABC238G] Cubic?

- 作者：World_Creater（UID 122836）
- 发布时间：2022-11-11 15:22
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/yqtivpqf

这道题在 $\rm AT$ 上有 $2254$ 的难度。

但是使用莫队的话好想好写，写的时候你会发现难度远不及 $2000$。

题目中要求我们判定区间乘积是否为一个完全立方数。

这个条件可以转化为：对区间乘积做质因数分解，所有质因数的次数均为 $3$ 的倍数（包括 $0$）。

直接算不仅这个乘积大到不可接受，而且复杂度也爆炸。

考虑使用莫队计算加入/删除一个数对质因数次数的贡献。

这部分可以通过对所有数进行预处理的得到，复杂度 $O(n \sqrt w)$。

然后在移动指针的过程中记录一个数组 $cnt_i$ 表示 质因数 $i$ 的次数，修改时直接暴力增加减少即可。

这样处理的复杂度是 $O(n\sqrt n)$。

同时注意到 $10^6$ 范围内一个数最多有 $7$ 个本质不同的质因数，实现时注意常数优化。

代码：
```cpp
#include<bits/stdc++.h>
#pragma GCC optimize("Ofast")
using namespace std;
int n,q,a[200005],sz,ans[200005],cnt[1000005],cnt1,cnt2;
vector<pair<int,int> > pm[200005];
struct query{
	int l,r,id;
	bool operator <(const query &b) const
	{
		return l/sz!=b.l/sz?l<b.l:(l/sz)&1?r<b.r:r>b.r;//奇偶化排序
	}
}qu[200005];
void add(int x)
{
	for(auto [i,j]:pm[x])
	{
		if(cnt[i]==0)
		{
			cnt1++;
		}
		if(cnt[i]!=0&&cnt[i]%3==0)
		{
			cnt2--;
		}
		cnt[i]+=j;
		if(cnt[i]%3==0)
		{
			cnt2++;
		}	
	}
}
void del(int x)
{
	for(auto [i,j]:pm[x])
	{
		if(cnt[i]%3==0)
		{
			cnt2--;
		}
		cnt[i]-=j;
		if(cnt[i]==0)
		{
			cnt1--;
		}
		if(cnt[i]!=0&&cnt[i]%3==0)
		{
			cnt2++;
		}

	}
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	sz=max(2.0,n/sqrt(q));
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		int x=a[i];
		for(int j=2;j<=x&&j*j<=a[i];j++)
		{
			int cnt=0;
			while(x%j==0)
			{
				cnt++;
				x/=j;
			}
			if(cnt) pm[i].emplace_back(j,cnt);//将相同的质因数打包装入，优化效率
		}
		if(x!=1) pm[i].emplace_back(x,1);
	}
	for(int i=1;i<=q;i++)
	{
		cin>>qu[i].l>>qu[i].r;
		qu[i].id=i;
	}
	sort(qu+1,qu+1+q);
	int l=1,r=0;
	for(int i=1;i<=q;i++)
	{
		while(l>qu[i].l) add(--l);
		while(r<qu[i].r) add(++r);
		while(l<qu[i].l) del(l++);
		while(r>qu[i].r) del(r--);
		ans[qu[i].id]=(cnt1==cnt2);
	}
	for(int i=1;i<=q;i++)
	{
		cout<<(ans[i]?"Yes\n":"No\n");
	}
}
```

---

### 题解 3：AT_abc238_g [ABC238G] Cubic? 题解

- 作者：Elairin176（UID 592238）
- 发布时间：2024-08-26 14:14
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/w94zhr6m

[传送门](https://www.luogu.com.cn/problem/AT_abc238_g)    
## 题意
给定一个长度为 $n$ 的数列 $a$，$q$ 次询问一段区间 $[l,r]$ 的积是否为完全立方数。   
## 解法
这是一个完全 $\mathcal{O}(q\sqrt n)$ 的做法，且常数严格优于其他自称是这个复杂度的做法。   
应该是目前除哈希外的最优解。    
我们注意到，一个完全立方数进行质因数分解后，每个质数相对应的指数一定是 $3$ 的倍数，反之也成立。    
那么我们可以对 $a$ 数列中的所有数进行质因数分解。   
注意到 $a_i\le10^6$，且质因数分解后大于其根号的质数最多只有一个，故我们可以考虑根号分治。   
令 $m=\max\limits_{i=1}^n a_i$（即值域），则对于不大于 $\sqrt m$ 的质因数，我们可以直接使用前缀和判断。这一部分的复杂度是 $\mathcal{O}(n\operatorname{p}(\sqrt m))$ 的。其中 $\operatorname{p}(n)$ 表示不大于 $n$ 的质数数量，本题为 $168$。   
对于大于 $\sqrt m$ 的质因数，我们可以对所有询问离线跑莫队。莫队的过程中实时记录每个质因数的出现次数和不为 $3$ 倍数的质因数数量即可。这一部分的复杂度是 $\mathcal{O}(q\sqrt n)$ 的。  
那么本题就结束了，总复杂度 $\mathcal{O}(q\sqrt n+n\operatorname{p}(\sqrt m))$，当然这里也可以看作是 $\mathcal{O}(q\sqrt n)$。   
[Code](https://atcoder.jp/contests/abc238/submissions/57145875)

---

### 题解 4：[ABC238G] Cubic?

- 作者：Tx_Lcy（UID 253608）
- 发布时间：2022-11-11 15:07
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/d909kt97

[题目传送门](https://www.luogu.com.cn/problem/AT_abc238_g)

## 思路

莫队 yyds！

我们可以先预处理，对于每个 $a_i$ 都分解质因数，时间复杂度 $\mathcal O(n \times \sqrt {a_i})$。

然后分块，跑莫队，设标记数组为 $mp_i$ 表示当前区间内质因子 $i$ 的出现次数。

每一次指针移动的时候更改一下 $mp_i$，然后判断一下是否所有的 $mp_i$ 都模 $3$ 余 $0$ 即可。

这样直接做复杂度 $\mathcal O(n \sqrt n \log a_i)$，加上 $\verb!Ofast!$ 后可以通过此题。

但是有一种奇妙的优化，如果 $a_i$ 有 $k$ 个质因子 $j$，我们把这 $k$ 个数打包放入 $mp_i$，加上 $\verb!Ofast!$ 后可以用 $1200$ 毫秒的时间通过本题。

## 代码

以下是没有加优化的朴素莫队：

```cpp
#pragma GCC optimize("Ofast")
#include<bits/stdc++.h>
using namespace std;
int const N=1e6+10;
struct node{int l,r,id;}q[N];vector<int>a[N];
int bel[N],now,ans[N],mp[N];
inline bool cmp(node x,node y){
	if (bel[x.l]!=bel[y.l]) return bel[x.l]<bel[y.l];
	return bel[x.l]&1?x.r>y.r:x.r<y.r;
}
inline void add(int x){
	for (int k:a[x]){
		if (mp[k]==2) --now;else if (!mp[k]) ++now;
		++mp[k];mp[k]%=3;
	}
}
inline void del(int x){
	for (int k:a[x]){
		if (mp[k]==1) --now;else if (!mp[k]) ++now;
		mp[k]+=2;mp[k]%=3;
	}
}
inline void solve(){
    int n,m;cin>>n>>m;
    for (int i=1;i<=n;++i){
        int x;cin>>x;
        for (int j=2;j*j<=x;++j) while (x%j==0) a[i].push_back(j),x/=j;
        if (x^1) a[i].push_back(x);
    }
    int l=max(2.0,n/sqrt(m));
    for (int i=1;i<=n;++i) bel[i]=i/l;
    for (int i=1;i<=m;++i) cin>>q[i].l>>q[i].r,q[i].id=i;
    sort(q+1,q+m+1,cmp);
    l=1;int r=0;
	for (int i=1;i<=m;++i){
		while (l<q[i].l) del(l++);
		while (l>q[i].l) add(--l);
		while (r<q[i].r) add(++r);
		while (r>q[i].r) del(r--);
		ans[q[i].id]=now;
	}
    for (int i=1;i<=m;++i)
        if (!ans[i]) cout<<"Yes\n";
        else cout<<"No\n";
}
signed main(){
	ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    int t=1;while (t--) solve();
    return 0;
}
```

---

### 题解 5：abc238g 题解

- 作者：SkyRainWind（UID 84042）
- 发布时间：2023-02-09 10:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/r9p5gt2w

- 法一

很多题解中讲到的方法，将询问离线，然后莫队即可（考虑删去一个位置和添加一个位置对答案的贡献），此处不再赘述了，AT 上跑了 [2.7s](https://atcoder.jp/contests/abc238/submissions/38726798)。

- 法二

标程的做法，考虑将原数质因数分解之后我们只对指数 $b_i\bmod 3$ 感兴趣，因此我们直接对指数对 $3$ 取模，这样一来我们只需要判断 $a_l \times ... \times a_r$ 是否为 $1$ 即可，利用前缀积容易判断。

但是还有一个问题，直接乘还是会炸。考虑取模，类似 hash 的思想，[可以证明冲突的概率很小](https://atcoder.jp/contests/abc238/editorial/3358)，如果实在不放心就多来几个模数。

AT 上只跑了 [0.3s](https://atcoder.jp/contests/abc238/submissions/38727129)。

```cpp
// by SkyRainWind
#include <bits/stdc++.h>
#define mpr make_pair
#define debug() cerr<<"Yoshino\n"
#define pii pair<int,int>
#define pb push_back

using namespace std;

typedef long long ll;
typedef long long LL;

const int inf = 1e9, INF = 0x3f3f3f3f, maxn = 2e5+5, maxm=1e6+5, mod=1e9+33;

int n,q,a[maxn],blo;
struct que{int l,r,id;}qu[maxn];
int notpm[maxm], pm[maxm], pcnt=0, least[maxm];
int pref[maxn],cubdiv[maxn];

void xxs(){
	notpm[1] = 1;
	for(int i=2;i<=maxm-5;i++){
		if(!notpm[i]){
			pm[++pcnt]=i;
			least[i] = pcnt;
		}
		for(int j=1;j<=pcnt && i*pm[j]<=maxm-5;j++){
			notpm[i*pm[j]] = 1;
			least[i*pm[j]] = j;
			if(i%pm[j] == 0)break;
		}
	}
}

int pw(int x,int y){
	if(y==0)return 1;
	if(y==1)return x;
	int mid=pw(x,y>>1);
	if(y&1)return 1ll*mid*mid%mod*x%mod;
	return 1ll*mid*mid%mod;
}

signed main(){
	xxs();
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++)scanf("%d",&a[i]);
	
	pref[0] = 1;
	for(int i=1;i<=n;i++){
		int b = a[i];
		int tmp = 1;
		pref[i] = pref[i-1];
		while(b != 1){
			int le = least[b], cnt = 0;
			while(least[b] == le){
				b /= pm[le];
				++ cnt;
			}
			int inv = pw(pm[le], mod-2);
			for(int j=1;j<=cubdiv[le];j++)pref[i]=1ll*pref[i]*inv%mod;
			(cubdiv[le] += cnt) %= 3;
			for(int j=1;j<=cubdiv[le];j++)pref[i]=1ll*pref[i]*pm[le]%mod;
		}
	}
	
	for(int i=1;i<=q;i++){
		int x,y;scanf("%d%d",&x,&y);
//		printf("%d %d\n",pref[x-1],pref[y]);
		if(pref[x-1] == pref[y])puts("Yes");
		else puts("No");
	}
	
	return 0;
}
```

---

### 题解 6：abc238g题解

- 作者：gdf_yhm（UID 754153）
- 发布时间：2023-12-23 16:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/99xaek3e

[abc238g](https://www.luogu.com.cn/problem/AT_abc238_g)

[Cubic?](https://atcoder.jp/contests/abc238/tasks/abc238_g)


### 思路

莫队 $O(n\sqrt n\log a_i)$。

哈希。

把 $a_i$ 质因数分解，指数模 $3$。直接乘过大，考虑哈希。每个质数的指数和都因为 $3$ 的倍数。

即：所有数的出现次数和是否都为 $k$ 的倍数。

法一：前缀和。给每个质数随机 $val_i$，$a_i=\sum val_p$，做前缀和。如果是完全立方数可推出 $sum_r-sum_{l-1}\mod 3=0$。因为对 $k$ 取模，所以 $val_p$ 可看作从$[0,k-1]$ 中随机。显然只做一次是不行的，重复 $b$ 次。可以大概认为单次正确率为 $\frac{1}{k}$，一道题正确率 $(1-(\frac{1}{k})^b)^{qT}$，$T$ 是测试点数。

法二：异或。给每个质数随机 $val_{i,0}$ 到 $val_{i,k-2}$ 共 $k-1$ 个值，令 $val_{i,k-1}=\oplus_{j=0}^{k-2} val_{i,j}$。从前往后，如果当前 $a_i$ 有质因数 $p$ 且 $p$ 在 $a_i$ 前已经出现 $num_p$ 次，$num_p$ 对 $k$ 取模，$hsh_i$ 异或上 $val_{p,num_p}$。做前缀异或和，如果是完全立方数可推出 $sum_r\oplus sum_{l-1}=0$。因为是异或，所以错误率极低。

法一适合 $k$ 较大，法二适合 $k$ 较小，代码用法二。

另外，既然不用莫队，可以把复杂度优化到 $O(n\log n)$，筛质数的时候记录 $g_i$ 表示 $i$ 最小的质因数。

### code

```cpp
int n,m;
int pre[maxn],cnt;
int g[maxn],f[maxn];
bool vis[maxn];
int val[maxn][3],num[maxn];
void s(int n){
	for(int i=2;i<=n;i++){
		if(!vis[i]){
			pre[++cnt]=i;g[i]=i;
			val[i][0]=rand()*rand()%inf;
			val[i][1]=rand()*rand()%inf;
			val[i][2]=val[i][0]^val[i][1];
		}
		for(int j=1;j<=cnt&&i*pre[j]<=n;j++){
			vis[i*pre[j]]=1;g[i*pre[j]]=pre[j];
			if(i%pre[j]==0)break;
		}
	}
}
void work(){
	srand(time(0));
	n=read();s(maxn-10);m=read();
	for(int i=1;i<=n;i++){
		int x=read();
		while(g[x]){
			f[i]^=val[g[x]][num[g[x]]%3];
			num[g[x]]++;
			x/=g[x];
		}
//		cout<<f[i]<<" ";
		f[i]^=f[i-1];
	}
	while(m--){
		int u=read(),v=read();
		if((f[v]^f[u-1])==0)printf("Yes\n");
		else printf("No\n");
	}
}
```

---

### 题解 7：[ABC238G] Cubic? 题解

- 作者：LIUYC_C（UID 819273）
- 发布时间：2023-10-27 20:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3fbjdc9q

[题目链接](https://www.luogu.com.cn/problem/AT_abc238_g)。

题意不再赘述。

## 解决思路：

具体来说就是对于连乘，我们很明显是存不下，也接受不了的，考虑转化题意，不难发现，对于连乘，我们的目标是求出区间之积是否为一个自然数的立方和，那么也就是说一段区间得要是可以分成三份的，这三份，每一份的乘积是一个相同的数，

那么我们可以转化为他们的质因数相乘，这样我们的完全立方数的问题，也就转化为了对于区间内每一个质因数个数应该是三的倍数的问题。

因此我们的问题就转化为了，统计区间内质因数的个数，因为是统计出现次数，我们就很显然地想到了莫队算法，它可以以 $O(n\sqrt n)$ 的时间复杂度求出区间内每一个数的出现次数，在给定的时间范围和数据范围下可以通过。

具体我们还需要找到每一个数的质因数，时间复杂度为 $O(n\sqrt w)$ ，其中 $w$ 
是值域。

因此可以得到总的时间复杂度为 $O(n\sqrt n)$ ，有点卡常，最慢的点我跑了 $2.9s$，因此需要使用奇偶化排序，并且不要开 long long。

## 代码实现：
```cpp
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdio>
#include <cmath>
#include <vector> 
#include <unordered_map>
const int N=2e5+10,M=1e6+10,mod=998244353;
int hashs[M];
#define inf 0x3f3f3f3f
using namespace std;
int a[N];
typedef pair<int,int> PII;
vector<PII>p[N];
void divide(int x,int id){
    if(x==1){
        p[id].push_back({1,3});
        return;
    }
    for(int i=2;i<=x/i;i++){
        if(x%i==0){
            int s=0;
            while(x%i==0){
                x/=i;
                s++;
            }
        
           p[id].push_back({i,s});
        }
    }
    if(x>1) p[id].push_back({x,1});  
}




bool ans[N];

struct node{
    int l;
    int r;
    int id;
}ask[N];
int pos[N];
int f;


bool cmp(node a,node b){
    if(pos[a.l]!=pos[b.l])return a.l<b.l;
    if(pos[a.l]&1){
        return a.r<b.r;
    }
    else return a.r>b.r;
}


bool st[M];

void add(int id){
    for(auto t:p[id]){
        hashs[t.first]+=t.second;
        if(hashs[t.first]%3!=0&&!st[t.first]){
            f++;
            st[t.first]=1;
        }
        else if(hashs[t.first]%3==0&&st[t.first]){
            f--;
            st[t.first]=0;
        }
    }
}

void del(int id){
    for(auto t:p[id]){
        hashs[t.first]-=t.second;
        if(hashs[t.first]%3!=0&&!st[t.first]){
            f++;
            st[t.first]=1;
        }
        else if(hashs[t.first]%3==0&&st[t.first]){
            f--;
            st[t.first]=0;
        }
    }
}

void Thesun(){
    int n,q;
    cin>>n>>q;
    int maxn=sqrt(n);
    
    for(int i=1;i<=n;i++){
        cin>>a[i];
        divide(a[i],i);
        pos[i]=i/maxn;
    }
 

    for(int i=1;i<=q;i++){
        cin>>ask[i].l>>ask[i].r;
        ask[i].id=i;
    }
    sort(ask+1,ask+q+1,cmp);

    int l=1,r=0;
    for(int i=1;i<=q;i++){
        while(l>ask[i].l)add(--l);
        while(r<ask[i].r)add(++r);
        while(l<ask[i].l)del(l++);
        while(r>ask[i].r)del(r--);
        ans[ask[i].id]=f;
    }
    for(int i=1;i<=q;i++){
        if(ans[i]==0)cout<<"Yes"<<endl;
        else cout<<"No"<<endl;
    }
  
    return;

}


signed main(){

#ifndef ONLINE_JUDGE
    freopen("bigdate.in","r",stdin);

#endif
    ios::sync_with_stdio(false);
    int t=1;
    //cin>>t;
    while(t--){
        Thesun();
    }
    return 0;

	
}



```

---

### 题解 8：AT_abc238_g [ABC238G] Cubic? 题解

- 作者：CRTL_xzh2009（UID 513054）
- 发布时间：2023-08-12 22:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rzljgtwo

**采用莫队算法解决此题。**

1. 分解质因~~只因~~数。**（大佬略过）**

这里要用 $\Theta (\log n)$ 的算法，要不然超。

用线性筛预处理 $10^{6}$ 以内的质数，同时 $fist$ 数组中记录每个合数的最小质因数；（温馨提示一下啊：不要用 `first`，与 `map` 重了啊，可能会死~~死了很多遍了~~）

对于分解某个数 $x$ 时，先将其最小的质因数 $fist[x]$ 拿走，再将 $x$ 除上 $fist[x]$ 的对应因子拿走，重复如此，直到 $x=1$。

2. 奇偶排序优化

插入元素时，对该元素每个质因数**分别**插入，设质因数为 $x$：


```cpp
int t=++c[x]%3;
if(t==1)ans++;
if(t==0)ans--;
```

删除元素时，对该元素每个质因数**分别**删除，设质因数为 $x$：


```cpp
int t=--c[x]%3;
if(t==2)ans++;
if(t==0)ans--;
```

之后就是基础莫队操作了。

3. 代码

```cpp
#include<bits/stdc++.h> 
using namespace std;
#define N 200005
#define M 1000005
#define ll long long
bool vis[M];
int prim[M],cnt,fist[M];
void Prime(){ /分解质因数
	for(int i=2;i<M;++i){
        if(vis[i]==0)prim[++cnt]=i,fist[i]=i;
        for(int j=1;j<=cnt&&prim[j]*i<M;j++){
            vis[prim[j]*i]=1;
            fist[prim[j]*i]=prim[j];
            if(i%prim[j]==0)break;
        }
    }
}
int a[N],n,m;
vector<int> pf[N];
void Facts(){
	Prime();
	for(int i=1;i<=n;++i){
		int x=a[i];
		while(x!=1){
			int p=fist[x];
			pf[i].push_back(p),x/=p;
		}
	}
}
int c[M],qans[N],bl,ans;
struct Query{int l,r,id;}q[N];
bool operator<(const Query &a, const Query &b){
	return a.l/bl^b.l/bl? a.l<b.l:a.l/bl&1?a.r>b.r:a.r<b.r;
}
void Add(int p){
	for(int &x: pf[p]){ //奇偶排序优化
		int t=++c[x]%3;
		if(t==1)ans++;
		if(t==0)ans--;
	}
}
void Del(int p){
	for(int &x: pf[p]){ //奇偶排序优化
		int t=--c[x]%3;
		if(t==2)ans++;
		if(t==0)ans--;
	}
}
int main(){ 
	scanf("%d%d",&n,&m); //读入
	for(int i=1;i<=n;++i)
		scanf("%d",a+i);
	Facts();
	for(int i=1;i<=m;++i){
		scanf("%d%d",&q[i].l,&q[i].r);
		q[i].id=i;
	}
	bl=(int)sqrt(n);
	sort(q+1,q+m+1);
	for(int i=1,L=0,R=-1;i<=m;++i){//莫队操作
		while(R<q[i].r)Add(++R);
		while(L>q[i].l)Add(--L);
		while(R>q[i].r)Del(R--);
		while(L<q[i].l)Del(L++);
		qans[q[i].id]=ans;
	}
	for(int i=1;i<=m;++i)//按要求输出即可
		if(qans[i])puts("No");
		else puts("Yes");
	return 0;
}
```

很久没写了，通个过呗( $\LaTeX$ 很差，见谅）。

---

### 题解 9：AT_abc238_g Cubic?

- 作者：TernaryTree（UID 362750）
- 发布时间：2023-11-30 21:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ld97m3n0

Hash 大法好啊！高贵的 polylog 做法，吊打低劣的根号莫队。/qiang

把每个数质因数分解，可以线性筛处理出每个数的最小质因数。则询问为，区间 $[l,r]$ 所以质数出现次数是否都为 $3$ 的倍数。做一个哈希。对每个质数扔上一个随机权值。

定义两个数的“三进制异或”为，其三进制表示下，每一位都为前者这一位上减去后者模 $3$ 的余数。注意其不满足交换律，但是无所谓。

然后我们就可以把一个数表示为其若干个质因数的随机权值的三进制异或和。

一个区间满足条件，可转化为其权值异或和为 $0$。于是预处理异或前缀和，判断 $l-1$ 和 $r$ 的前缀异或是否相同即可。

我一开始不知道哈希正确性如何，所以对每个质数开了 $m=10$ 个随机权值，复杂度是 $\Theta(V+nm\log V+\dfrac{Vm}{\ln V}+mq)$；但是我取 $m=1$ 交了两三发也都过了，好像哈希撞错的概率很小，所以复杂度是 $\Theta(V+n\log V+q)$ 的，瞬间就把莫队吊打了。

代码不放了。

---

### 题解 10：Time：2.999/3.000s——ABC238G

- 作者：Disjoint_cat（UID 549499）
- 发布时间：2023-11-13 10:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pg3o06dx

# [ABC238G Cubic?](https://www.luogu.com.cn/problem/AT_abc238_g)

## 题意

给出长为 $n$ 的序列 $a_1,\ldots,a_n$。有 $q$ 次询问，每次询问给出 $l,r$，你需要回答 $\prod\limits_{i=l}^ra_i$ 是否是完全立方数。

$n,q\le2\times10^5,a_i\le10^6$。

## 题解

首先，因为 $2\times3\times5\times7\times11\times13\times17\times19>10^6$，所以一个数字的不同质因数个数 $t$ 最多为 $7$。

一个数是完全立方数，当且仅当其所有质因子出现次数都是 $3$ 的倍数。

那么考虑将所有数质因数分解，查询时把 $a_l\sim a_r$ 的质因子全部加进去，再看看是否全部是 $3$ 的倍数即可。

时间复杂度呢？$\Theta(nqt)$，直接 T 飞。

考虑优化。

显然合并区间最坏需要 $\Theta(n)\sim\Theta(nt)$，所以直接寄了。

那怎么优化呢？再看看暴力做法：

> 查询时把 $a_l\sim a_r$ 的质因子全部**加进去**。

我们可以以 $\Theta(t)$ 的时间复杂度加入一个数并完成判断，而且 $t$ 很小。

可以快速加入和删除，咋做？

莫队！

直接按莫队板子的方法做，时间复杂度 $\Theta(n\sqrt qt)$。

这个时间复杂度较大，需要某些常数优化：

- [奇偶块排序](https://oi-wiki.org/misc/mo-algo/#%E6%99%AE%E9%80%9A%E8%8E%AB%E9%98%9F%E7%9A%84%E4%BC%98%E5%8C%96)
- 把相同的质因数压成一个，并用静态数组存。
- 多维数组把小的一维放前面，加快访问速度。

## Code

跑了 $2999$ 毫秒，不保证 ctj 的能通过。

[submission](https://atcoder.jp/contests/abc238/submissions/47432416)

```cpp
const int N=200005,P=N*5,K=450;
int lf[P],pri[N],pc;
void Init()
{
	FastIO;
	for(int i=2;i<P;i++)
	{
		if(!lf[i])pri[++pc]=i,lf[i]=i;
		for(int j=1;j<=pc&&i*pri[j]<P;j++)
		{
			lf[i*pri[j]]=pri[j];
			if(!(i%pri[j]))break;
		}
	}
}
int n,q;
int fc[N],fnum[7][N],fcnt[7][N];
int cnt[P],ccnt;
struct Q
{
	int l,r,id;
	bool ans;
}que[N];
void add(int id,int f)
{
	for(int i=0;i<fc[id];i++)
	{
		if(!cnt[fnum[i][id]])ccnt++;
		(cnt[fnum[i][id]]+=fcnt[i][id]*f+30)%=3;
		if(!cnt[fnum[i][id]])ccnt--;
	}
}
void Solve(int CASE)
{
	cin>>n>>q;
	for(int i=1;i<=n;i++)
	{
		int x;
		cin>>x;
		for(;x>1;x/=lf[x])
		{
			if(!fc[i]||lf[x]!=fnum[fc[i]-1][i])
				fnum[fc[i]][i]=lf[x],fcnt[fc[i]++][i]=1;
			else fcnt[fc[i]-1][i]++;
		}
	}
	for(int i=1;i<=q;i++)cin>>que[i].l>>que[i].r,que[i].id=i;
	sort(que+1,que+q+1,[](Q A,Q B){return A.l<B.l;});
	for(int i=1,j=1;i<=q;i+=K,j=!j)
		sort(que+i,que+min(i+K,q+1),[&](Q A,Q B)
		{return j?A.r<B.r:A.r>B.r;});
	int L=1,R=0;
	for(int i=1;i<=q;i++)
	{
		while(R<que[i].r)add(++R,1);
		while(L>que[i].l)add(--L,1);
		while(R>que[i].r)add(R--,-1);
		while(L<que[i].l)add(L++,-1);
		que[i].ans=!ccnt;
	}
	sort(que+1,que+q+1,[](Q A,Q B){return A.id<B.id;});
	for(int i=1;i<=q;i++)puts(que[i].ans?"Yes":"No");
}
```

---

### 题解 11：AT_abc238_g

- 作者：PCCP（UID 310773）
- 发布时间：2023-10-29 16:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w2nqh6m4

## 思路

区间询问，无修改，可以很显然地想到分块，然后就是莫队。每次看区间内的质因子的指数之和是否都是 $ 3 $ 的倍数即可。莫队这里就不多说了，很板的套路，这里只说如何优化卡常。

设 $ V $ 为数组值域。

可以用线性筛预处理出所有质数，发现 $ 10^6 $ 内只有不到 $ 78500 $ 个，无论是空间时间都勉强可以接受。随后对每一个数进行质因数分解，预处理出一个数组，表示每个 $ a_i $ 对应的所有质因子和其指数，这样预处理的时间复杂度是 $ O(n\sqrt{V}) $ 的。但是根据线性筛的原理，我们可以在线性筛的同时记录每一个数的最小质因数，这样可以优化到 $ O(n\log_2{V}) $。

可能会有人（包括我）觉得 $ a $ 数组内可能会有重复的数，进行重复的计算，而以值域为预处理数组的第一维。实际上在如此大的范围的数据下反而是不优的，由于我们不能优化的时间复杂度主要在查询，以 $ a $ 数组的下标作为第一维反而可以减少巨大查询量带来的连续寻址的时间常数。至于重复的我们可以用一个数组记录上一个该值出现的位置，直接复制粘贴。

然后对莫队算法使用常见的奇偶优化。

此外，减少取模次数，预处理数组中的指数可以提前取模。更优的，使用判断和加减法代替取模。其次，在可以的地方使用三目运算代替 `if` 等判断语句。如果可以保证数字很小，使用 `short` 代替 `int` 也是能快很多的。

最后火车头在 AT 上还是有点用的。

关于空间，我们可以计算得出 $ 10^6 $ 范围内的数最多有 $ 7 $ 个不同的质因数，所以预处理记录质因数与指数的二元数组的第二维只需要开很小。

时间复杂度：$ O(n\log_2{V}+n\sqrt{n}) $。

## 代码：

```cpp
#include<algorithm>
#include<iostream>
#include<cstring>
#include<cstdio>
#include<vector>
#include<cmath>
#include<queue>
#include<stack>
#include<list>
#include<set>
#pragma GCC optimize(3)
#pragma GCC target("avx")
#pragma GCC optimize("Ofast")
#pragma GCC optimize("inline")
#pragma GCC optimize("-fgcse")
#pragma GCC optimize("-fgcse-lm")
#pragma GCC optimize("-fipa-sra")
#pragma GCC optimize("-ftree-pre")
#pragma GCC optimize("-ftree-vrp")
#pragma GCC optimize("-fpeephole2")
#pragma GCC optimize("-ffast-math")
#pragma GCC optimize("-fsched-spec")
#pragma GCC optimize("unroll-loops")
#pragma GCC optimize("-falign-jumps")
#pragma GCC optimize("-falign-loops")
#pragma GCC optimize("-falign-labels")
#pragma GCC optimize("-fdevirtualize")
#pragma GCC optimize("-fcaller-saves")
#pragma GCC optimize("-fcrossjumping")
#pragma GCC optimize("-fthread-jumps")
#pragma GCC optimize("-funroll-loops")
#pragma GCC optimize("-fwhole-program")
#pragma GCC optimize("-freorder-blocks")
#pragma GCC optimize("-fschedule-insns")
#pragma GCC optimize("inline-functions")
#pragma GCC optimize("-ftree-tail-merge")
#pragma GCC optimize("-fschedule-insns2")
#pragma GCC optimize("-fstrict-aliasing")
#pragma GCC optimize("-fstrict-overflow")
#pragma GCC optimize("-falign-functions")
#pragma GCC optimize("-fcse-skip-blocks")
#pragma GCC optimize("-fcse-follow-jumps")
#pragma GCC optimize("-fsched-interblock")
#pragma GCC optimize("-fpartial-inlining")
#pragma GCC optimize("no-stack-protector")
#pragma GCC optimize("-freorder-functions")
#pragma GCC optimize("-findirect-inlining")
#pragma GCC optimize("-fhoist-adjacent-loads")
#pragma GCC optimize("-frerun-cse-after-loop")
#pragma GCC optimize("inline-small-functions")
#pragma GCC optimize("-finline-small-functions")
#pragma GCC optimize("-ftree-switch-conversion")
#pragma GCC optimize("-foptimize-sibling-calls")
#pragma GCC optimize("-fexpensive-optimizations")
#pragma GCC optimize("-funsafe-loop-optimizations")
#pragma GCC optimize("inline-functions-called-once")
#pragma GCC optimize("-fdelete-null-pointer-checks")
#pragma GCC optimize(2)
using namespace std;
typedef pair<int,short> PII;
const int N=2e5+10;
const int M=1e6+10;
const int P=78500;
int n,q,len,maxn,pi[P],minp[M],tot,a[N],dexr,last[M];
short qry[P],sig[N];
bool st[M],ans[N];
struct node{
	int id,l,r,lb;
}que[N];
PII num[M][10];
void ycl(){
    for(int i=2;i<=M;i++){
        if(st[i]==0){
            pi[++tot]=i;
            minp[i]=tot;
        }
        for(int j=1;pi[j]<=M/i;j++){
            st[i*pi[j]]=1;
            if(minp[i*pi[j]]==0){
            	minp[i*pi[j]]=j;
			}
            if(i%pi[j]==0){
                break;
            } 
        }
    }
}
bool cmp(node a, node b){
    return (a.lb ^ b.lb) ? a.lb < b.lb : (a.lb & 1 ? a.r < b.r : a.r > b.r);
}
void add(int x){
	for(short it=1;it<=sig[x];it++){
		PII p=num[x][it];
		int pre=qry[p.first],ne=pre+p.second;
		if(ne>=3)
			ne-=3;
		if(pre==0&&ne)
			++dexr;
		else if(pre&&ne==0)
			--dexr;
		qry[p.first]=ne;
	}
}
void del(int x){
	for(short it=1;it<=sig[x];it++){
		PII p=num[x][it];
		int pre=qry[p.first],ne=pre-p.second+3;
		if(ne>=3)
			ne-=3;
		if(pre==0&&ne)
			++dexr;
		else if(pre&&ne==0)
			--dexr;
		qry[p.first]=ne;
	}
}
int read(){
    int x=0;
    char ch=getchar();
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x;
}
signed main(){
	n=read(),q=read();
	ycl();
	len=ceil((double)sqrt(n));
	int tem,p,i,j;
	short cnt;
	for(i=1;i<=n;++i){
		a[i]=read();
		maxn=max(maxn,a[i]);
		if(last[a[i]]){
			sig[i]=sig[last[a[i]]];
			for(j=1;j<=sig[last[a[i]]];j++){
				num[i][j]=num[last[a[i]]][j];
			}
		}
		else{
			tem=a[i];
			while(tem!=1){
				p=minp[tem],cnt=0;
				while(tem%pi[p]==0){
					tem/=pi[p],++cnt;
					cnt=cnt>=3?cnt-3:cnt;
				}
				num[i][++sig[i]]=PII(p,cnt);
			}
		}
		if(last[a[i]]==0){
			last[a[i]]=i;
		}
	}
	int ta=0,he=1,l,r;
	for(i=1;i<=q;++i){
		l=read(),r=read();
		que[i].id=i,que[i].l=l,que[i].r=r,que[i].lb=(l-1)/len;
	}
	sort(que+1,que+q+1,cmp);
	for(i=1;i<=q;++i){
		l=que[i].l,r=que[i].r;
		while(ta<r)
			add(++ta);
		while(he>l)
			add(--he);
		while(ta>r)
			del(ta--);
		while(he<l)
			del(he++);
		ans[que[i].id]=(dexr);
	}
	for(i=1;i<=q;++i){
		if(ans[i])
			puts("No");
		else
			puts("Yes");
	}
}
```

---

### 题解 12：ABC238G题解

- 作者：CarroT5656（UID 607102）
- 发布时间：2023-07-07 15:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uybijal4

**题目大意**

给定你一个长度为 $N$ 的序列 $A$，有 $Q$ 次询问，每次问你 $\prod\limits_{i=l}^ra_i$ 是不是完全立方数。

**解法分析**

显然直接算乘积会炸。

你考虑将乘积进行质因数分解，变成 $p_1^{k_1}\times p_2^{k_2}\times\cdots\times p_m^{k_m}$。

如果 $\forall i(1\le i\le m)$，都有 $k_i$ 是 $3$ 的倍数，那么乘积就是完全立方数。

乘积的质因数分解显然就是 $a_l$ 到 $a_r$ 每个数的质因数分解加起来，可以预处理。

但是不能每次都把它加起来。考虑莫队，每次在对应的质因数上进行加或减。

$10^6$ 以内的数最多有 $7$ 个本质不同的质因数，所以时间复杂度是对的。

时间复杂度为 $O(n\sqrt{n}\log w)$，注意常数优化就能过。

**Code**

```cpp
#pragma GCC optimize("Ofast")
#include<bits/stdc++.h>
#define ll long long
#define F first
#define S second
#define pb push_back
#define N 200005
using namespace std;
typedef pair<ll,ll> pll;
ll n,q,a[N],ans[N],cnt,cnt2,bl,mp[N<<3];
struct qry{ll l,r,id;}p[N];
vector<pll> v[N];
bool cmp(qry a,qry b){return (a.l/bl!=b.l/bl?a.l<b.l:(a.l/bl)&1?a.r<b.r:a.r>b.r);}
void add(ll x){
	for(pll i:v[x]){
		if(mp[i.F]==0) cnt++;
		if(mp[i.F]!=0&&mp[i.F]%3==0) cnt2--;
		mp[i.F]+=i.S;
		if(mp[i.F]%3==0) cnt2++;
	}
}
void del(ll x){
	for(pll i:v[x]){
		if(mp[i.F]%3==0) cnt2--;
		mp[i.F]-=i.S;
		if(mp[i.F]==0) cnt--;
		if(mp[i.F]!=0&&mp[i.F]%3==0) cnt2++;
	}
}
int main(){
	scanf("%lld%lld",&n,&q);
	bl=max(2.0,n/sqrt(q));
	for(ll i=1;i<=n;i++){
		scanf("%lld",&a[i]);
		ll k=a[i];
		for(ll j=2;j<=k&&j*j<=a[i];j++){
			ll cnt1=0;
			while(k&&k%j==0) k/=j,cnt1++;
			if(cnt1) v[i].pb({j,cnt1});
		}
		if(k!=1) v[i].pb({k,1}); 
	}
	for(ll i=1;i<=q;i++) scanf("%lld%lld",&p[i].l,&p[i].r),p[i].id=i;
	sort(p+1,p+q+1,cmp);
	ll l1=1,r1=0;
	for(ll i=1;i<=q;i++){
		ll l=p[i].l,r=p[i].r;
		while(l1>l) add(--l1);
		while(r1<r) add(++r1);
		while(l1<l) del(l1++);
		while(r1>r) del(r1--);
		ans[p[i].id]=(cnt==cnt2);
	}
	for(ll i=1;i<=q;i++) cout<<(ans[i]?"Yes\n":"No\n");
	return 0;
}
```

---

### 题解 13：ABC238G 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2023-01-23 18:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l00akky7

# ABC238G 题解



## 思路分析

设 $w=\max_{i=1}^n\{a_i\}$，即 $a_i$ 的值域

区间查询，无修改操作，考虑用莫队维护。

显然，维护每个质因子出现次数，每次加入或删除某个 $a_i$，就枚举其所有的质因子进行修改，动态维护出现次数 $\bmod 3\ne 0$ 的质因子数量即可

时间复杂度 $\Theta(n\sqrt w+n\sqrt n\log a)$，可能会被卡常，考虑一个显然的优化：对于同一个质因数统计其出现次数，这样每次加入或删除某个 $a_i$ 时只需要考虑其所有本质不同质因子的数量。

由于 $a_i\le 10^6<2\times 3\times 5\times 7\times 11\times 13\times 17\times 19$，因此每个数的本质不同质因子数不超过 $7$ 个，因此端点的左移右移操作复杂度可以近似看成 $\Theta(1)$ 的。

（近似）时间复杂度 $\Theta(n\sqrt w+n\sqrt n)$，瓶颈在预处理质因数分解和莫队移动上。

本题时限稍紧，可能要注意一下代码实现的常数。

## 代码呈现

```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
using namespace std;
const int MAXN=2e5+1,MAXV=1e6+1;
int a[MAXN],bel[MAXN];
vector <pii> factors[MAXN];
inline vector<pii> calc(int x) {
	vector <pii> ret;
	for(int i=2;i*i<=x;++i) {
		if(x%i!=0) continue;
		pii p=make_pair(i,0);
		while(x%i==0) x/=i,++p.second;
		ret.push_back(p);
	}
	if(x>1) ret.push_back(make_pair(x,1));
	return ret;
}
struct Query {
	int l,r,id;
	inline friend bool operator <(const Query &A,const Query &B) {
		if(bel[A.l]==bel[B.l]) {
			if(bel[A.l]%2==1) return A.r<B.r;
			else return A.r>B.r;
		}
		return bel[A.l]<bel[B.l];
	}
}	q[MAXN];
bool ans[MAXN];
int tot=0,cnt[MAXV];
inline void add(int i) {
	for(auto p:factors[i]) {
		int x=p.first,c=p.second;
		if(cnt[x]%3==0) ++tot;
		cnt[x]+=c;
		if(cnt[x]%3==0) --tot;
	}
}
inline void del(int i) {
	for(auto p:factors[i]) {
		int x=p.first,c=p.second;
		if(cnt[x]%3==0) ++tot;
		cnt[x]-=c;
		if(cnt[x]%3==0) --tot;
	}
}
signed main() {
	int n,m;
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;++i) {
		scanf("%d",&a[i]);
		factors[i]=calc(a[i]);
	}
	int k=sqrt(n);
	for(int i=1;i<=n;++i) bel[i]=(i+k-1)/k;
	for(int i=1;i<=m;++i) scanf("%d%d",&q[i].l,&q[i].r),q[i].id=i;
	sort(q+1,q+m+1);
	int l=1,r=0;
	for(int i=1;i<=m;++i) {
		if(l<q[i].l) for(int j=l;j<q[i].l;++j) del(j);
		if(l>q[i].l) for(int j=q[i].l;j<l;++j) add(j);
		if(r<q[i].r) for(int j=q[i].r;j>r;--j) add(j);
		if(r>q[i].r) for(int j=r;j>q[i].r;--j) del(j);
		l=q[i].l,r=q[i].r;
		ans[q[i].id]=(tot==0)?true:false;
	}
	for(int i=1;i<=m;++i) puts(ans[i]?"Yes":"No");
	return 0;
} 
```

---

