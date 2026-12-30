# CF60D Savior

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF60D

## 题目描述

Misha 决定帮助 Pasha 和 Akim 重归于好。他有一个计划——消灭所有“笑蘑菇”。他知道笑蘑菇在大笑时很容易爆裂。蘑菇生长在草坪上，第 $t$ 块草坪上有 $a[t]$ 个蘑菇。

Misha 知道，生长蘑菇的草坪有一种独特的能力。一块草坪 $i$ 可以将笑声传递给另一块草坪 $j$，仅当存在一个整数 $b$，使得 $a[i]$、$a[j]$ 和 $b$ 的某种排列构成一个**美丽三元组**（$i \neq j$）。美丽三元组是指三个两两互质的数 $x, y, z$，满足以下条件：$x^2 + y^2 = z^2$。

Misha 想知道，他最少需要在多少块草坪上大笑，才能让所有笑蘑菇都爆裂。

## 输入格式

第一行包含一个整数 $n$（$1 \le n \le 10^6$），表示草坪的数量。
第二行包含 $n$ 个整数 $a_i$，表示第 $i$ 块草坪上的蘑菇数量（$1 \le a_i \le 10^7$）。所有数字互不相同。

## 输出格式

输出一个整数——最少的 Misha 需要大笑的草坪数量，使得所有蘑菇都爆裂。

## 样例

### 样例输入 #1

```text
1
2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
2
1 2
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
2
3 5
```

### 样例输出 #3

```text
1
```

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解 CF60D 【Savior】

- 作者：Jesselrj（UID 84786）
- 发布时间：2020-02-07 12:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hb1ddm2g

首先证明一下勾股数公式的正确性。

$a = n^2 - m^2$， $b = 2nm$， $c = n^2 + m ^2$

证明: 当$(a,b) = 1$时，如果$a,b$均为奇数, 则有$a^2+b^2\equiv 2\pmod{4}$，此时产生矛盾，$∴a$，$ b$间必有一数为偶数，不妨设$b =2k$。

$∵b^2 = c^2 - a^2$，

$∴$ 原式可等化为$4k^2 = (c+a)(c-a)$

显然右式为偶数，设$M = \frac{c+a}{2}$，$N = \frac{c-a}{2}$，显然，$N,M\in \mathbb{Z}^{+}$

若存在一质数$p$ 使得 $p|M$，$p|N$，则有$p|M+N(=c)$, $p|N-M(=a)$，从而，$p|c$，$p|a$，$∴p|b$，此时与$(a,b)=1$产生矛盾，$∴(M,N)=1$

根据算术基本定理，$k^2=p_1^{a_1}×p_2^{a_2}×p_3^{a_3}×…$，其中$a_1,a_2,a_3…$均为偶数，$p_1,p_2,p_3…$均为质数

若对于某个$p_i$，$M$的$p_i$因子个数为奇数个，则$N$所对应的$p_i$因子必为奇数个（否则加起来不为偶数），从而$p_i|M$，$p_i|N$，$(M,N)=p_i>1$与刚才的证明矛盾，$∴$对于所有质因子，$p_i^2|M$，$p_i^2|N$，即$M$，$N$都是平方数。

设$M=m^2$，$N=n^2$，从而有

$c+a = 2m^2$

$c-a = 2n^2$
 
(不会打大括号.....) 
  
 解得：

$c = n^2+m^2$

$a = n^2-m^2$
  
从而，$b = 2nm$。

证明出勾股数公式的正确性后，这道题就是一道大水题了，直接枚举勾股数，然后用并查集算连通块个数就完事了。

$\mathbb{code:}$
```cpp
#include <bits/stdc++.h>
#define Maxn 10010000
#define ll long long
using namespace std;

int fa[Maxn], n, ans; 

int find(int x) {
	return fa[x] == x ? x : fa[x] = find(fa[x]);
}

void merge(int x, int y) {
	if (!fa[x] || !fa[y]) return ;
	x = find(x), y = find(y);
	if (x == y) return ;
	fa[x] = y, ans--;
}

int gcd(int a, int b) {
	return !b ? a : gcd(b, a % b);
}

int main() {
	cin >> n, ans = n;
	for (int i = 1, x; i <= n; i++)
		scanf("%d", &x), fa[x] = x;
	for (ll y = 1; y <= 1e7; y++) {
		for (ll x = y + 1; 2 * x * y <= 1e7 && x * x - y * y <= 1e7; x++) {
			ll a = x * x - y * y, b = 2 * x * y, c = x * x + y * y;
			if (gcd(a, b) == 1) {
				merge(a, b);
				if (c <= 1e7) {
					merge(a, c);
					merge(b, c);
				}
			}
		}
	}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 2：勾股数，勾勾股股，勾股数股勾🤔。牙刷谱，牙牙刷刷，牙刷谱刷牙🪥。

- 作者：what_can_I_do（UID 658973）
- 发布时间：2025-12-24 11:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7bifoz28

[传送门](https://www.luogu.com.cn/problem/CF60D)

首先能想到一个暴力做法：枚举每一组勾股数，判断是否合法后对于其中出现在原序列的数两两连边，最后数连通块个数就是答案，过程用并查集维护。

有一个经典结论，对于任意一组勾股数 $(a,b,c)$，都可以表示成 $(k(m^2+n^2),k(m^2-n^2),2kmn)$。因为题目要求两两互质，所以符合要求的一组勾股数可以表示为 $((m^2+n^2),(m^2-n^2),2mn)$。枚举 $m$ 和 $n$ 就可以做到枚举每一组勾股数。

写完发现枚举到的勾股数只有大约 $4.5\times 10^6$ 组，判断是否互质需要一个 $\log$，运算量大约 $10^8$，能过。

判断一组勾股数是否两两互质只要判断其中两个数是否互质即可，挺好证的，这里就不证了，可以把常数优化到 $\frac{1}{3}$。

# CODE：
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
int n;
int a[1000010],maxv=0;
int dy[10000010];
int fa[1000010];
inline ll gcd(ll x,ll y){if(x<0||y<0) return x|y;while(y^=x^=y^=x%=y);return x;}
inline int Find(int k){if(k==fa[k]) return k;return fa[k]=Find(fa[k]);}
inline void Merge(ll x,ll y)
{
	if(x>maxv||y>maxv) return;
	int p1=dy[x],p2=dy[y];
	if(!p1||!p2) return;
	int fx=Find(p1),fy=Find(p2);
	if(fx!=fy) fa[fx]=fy;
}
int main()
{
	scanf("%d",&n);
	for(register int i=1;i<=n;i++) scanf("%d",&a[i]),dy[a[i]]=i,maxv=max(maxv,a[i]);
	for(register int i=1;i<=n;i++) fa[i]=i;
	for(register ll i=1;i*i<=maxv;i++)
		for(register ll j=i+1;j<=maxv;j++)
		{
			ll s1=j*j-i*i,s2=j*j+i*i,s3=2*j*i;
			if(max(s1,s3)>maxv) break;
			if(gcd(s1,s2)!=1) continue;
			Merge(s1,s3),Merge(s1,s2),Merge(s2,s3);
		}
	int ans=0;
	for(register int i=1;i<=n;i++) if(Find(i)==i) ans++;
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 3：题解：CF60D Savior

- 作者：OTn53（UID 658198）
- 发布时间：2025-12-25 12:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ofe8hruz

题面传送门：[CF60D Savior](https://www.luogu.com.cn/problem/CF60D)。

首先 $(k(m^2-n^2),2kmn,k(m^2+n^2))$ 可以覆盖所有的勾股数。

由于互质，那么显然 $k=1$，然后我们就可以暴力枚举 $n,m$ 来找到所有的勾股数，假设我们枚举了勾股数 $a,b,c$ 那么我们可以将数组中值为 $a,b,c$ 的数两两连边，最后答案显然为连通块的个数，并查集即可。

有一点细节，就是 $a,b,c$ 中最大的可以超过值域，这是 $b,c$ 要连边，具体的可以看代码。

```cpp
#include<bits/stdc++.h>
#define int long long
#define double long double
using namespace std;
const int N=1e7+10;
int mp[N],a[N],n,f[N],ans,mx; 
inline int read(){
	char c=getchar();
	int f=1,ans=0;
	while(c<48||c>57) f=(c==45?f=-1:1),c=getchar();
	while(c>=48&&c<=57) ans=(ans<<1)+(ans<<3)+(c^48),c=getchar();
	return ans*f;
}
int find(int x){
	if (f[x]==x) return x;
	return f[x]=find(f[x]);
}
inline void ins(int a,int b){
	if (a>mx||b>mx) return ;
	a=mp[a],b=mp[b];
	if (a==0||b==0) return ; 
	if (find(a)^find(b)) f[find(a)]=find(b);
}
main(){
	n=read();
	for (int i=1;i<=n;i++) mp[a[i]=read()]=f[i]=i,mx=max(mx,a[i]);
	for (int j=1;j*j<=mx;j++)
		for (int i=1;;i++){
			int a=i*i+j*j,b=i*i-j*j,c=2*i*j;
			if (max(b,c)>mx) break; 
			if (a>0&&b>0&&c>0&&__gcd(a,b)==1&&__gcd(a,c)==1&&__gcd(b,c)==1) ins(a,b),ins(a,c),ins(b,c);
		}
	int ans=0;
	for (int i=1;i<=n;i++) ans+=(f[i]==i);
	cout <<ans;
    return 0;
}
```

---

### 题解 4：CF60D Savior 题解

- 作者：黑影洞人（UID 285617）
- 发布时间：2022-11-13 15:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ttw3vc2x

题意：

>给你一堆数（单个组成连通块），若两两可以组成原始勾股数的其中两个那么合并，问你最后有多少个连通块。

首先，我们可以很快的码出模拟的代码：

只需要记录一下原始的数，然后开始枚举平方数，不断刷新答案。

```cpp
#include<cstdio>
#include<algorithm>
#include<cmath>
#include<map>
#define N 10000007
#define int long long
using namespace std;
int f[N],mx,ans,a[N];
int n;
int find(int x){return x==f[x]?x:f[x]=find(f[x]);}
void merge(int x,int y){
	x=find(x),y=find(y);
	if(x==y)return;
	if(!x||!y)return;
	f[x]=y;ans--;
}
map<long long,bool>mp;
signed main(){
	scanf("%lld",&n);ans=n;
	for(int i=1;i<=n;i++){
		scanf("%lld",&a[i]);
		mx=max(mx,a[i]);
		mp[a[i]]=1;
		f[a[i]]=a[i];
	}
	for(int i=1;i<=min((int)1e14,mx*mx);i+=2*sqrt(i)+1){
		for(int j=1;j<=n;j++){
			double chk=sqrt(i+a[j]*a[j]);
			int now=sqrt(i+a[j]*a[j]);
			if(chk!=now)continue;
			if(now==0)continue;
			if(now==i)continue;
			if(now==a[j])continue;
			if(i==a[j])continue;
			if(__gcd(a[j],now)==1&&mp.find(now)!=mp.end())merge(a[j],now);
		}
	}
	for(int i=1;i<=min((int)1e14,mx*mx);i+=2*sqrt(i)+1){
		for(int j=1;j<=n;j++){
			double chk=sqrt(i+a[j]*a[j]);
			int now=sqrt(i+a[j]*a[j]);
			if(chk!=now)continue;
			if(now==0)continue;
			if(now==i)continue;
			if(now==a[j])continue;
			if(i==a[j])continue;
			if(__gcd(a[j],i)==1&&mp.find(now)!=mp.end())merge(a[j],now);
		}
	}
	for(int i=1;i<=min((int)1e14,mx*mx);i+=2*sqrt(i)+1){
		for(int j=1;j<=n;j++){
			double chk=sqrt(a[j]*a[j]-i);
			int now=sqrt(a[j]*a[j]-i);
			if(chk!=now)continue;
			if(now==0)continue;
			if(now==i)continue;
			if(now==a[j])continue;
			if(i==a[j])continue;
			if(__gcd(a[j],i)==1&&mp.find(now)!=mp.end())merge(a[j],now);
		}
	}
	printf("%lld",ans);
	return 0;
}
```
当然这种方法复杂度高达 $O(na_{max})$ 显然是行不通的。

我们考虑对数字进行分解。

$$a^2+b^2=c^2,a,b,c\in Z$$

珂以被拆做：

$$(i^2-j^2)^2+4i^2j^2=(i^2+j^2)^2,i,j\in Z$$

显然，$a=|i^2-j^2|,b=2ij,c=i^2+j^2$

我们令 $j>i$，那么不断枚举 $i$ ,同时枚举 $j$，处理一下 $j$ 上限问题。

那么最高复杂度为 $O(n^{\frac{5}{4}}\times \log n)$

上代码：

```cpp
#include<cstdio>
#include<algorithm>
#define N 10000007
#define int long long
using namespace std;
bool mp[N*2];
int f[N],ans,n,mx;
int find(int x){return x==f[x]?x:f[x]=find(f[x]);}
void merge(int x,int y){
	int u=x,v=y;
	x=find(x),y=find(y);
	if(x==y)return;
	if(!x||!y)return;
	printf("%lld %lld\n",u,v);
	f[x]=y;ans--;
}
signed main(){
	scanf("%lld",&n);
	ans=n;
	for(int i=1;i<=n;i++){
		int x;
		scanf("%lld",&x);
		f[x]=x;
		mp[x]=1;
		mx=max(mx,x);
	}
	for(int i=1;i<=mx;i++){
		for(int j=i+1;2*i*j<=1e7&&j*j-i*i<=1e7;j++){
			int a=j*j-i*i,b=2*i*j,c=i*i+j*j;
			if(mp[a]+mp[b]+mp[c]<2)continue;
			if(__gcd(a,b)==1){
				merge(a,b);
				if(c<=1e7){
					merge(a,c);
					merge(b,c);
				}
			}
		}
	}
	printf("%lld",ans);
	return 0;
}

```

观察代码发现，实际上有很多优化工作珂以做。

例如先设置好 $mx$ 来枚举 $i$ 的上界，开一个 $mp$ 数组 
看上去复杂度很大的样子，实际上我们枚举的时候珂以加一些剪枝。
 
如：
```
if(mp[a]+mp[b]+mp[c]<2)continue;

```
珂以是复杂度趋近于 $O(n^{\frac{5}{4}})$ 乘以一个小常数，总体下来效率还是很高的。

于是拿下了最优解。

---

### 题解 5：题解 CF60D 【Savior】

- 作者：LJB00131（UID 54544）
- 发布时间：2020-02-05 16:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/llwwj5n2

对于所有的"可以传递"的，只需要放一个。所以题目让我们求的是联通块个数。

我们知道枚举勾股数的公式 $a = x^2 - y^2, b = 2xy , c = x^2 + y ^2$

当a, b 互质时，对于a的任意质因子p， 有$b^2 \equiv c^2$，所以显然$c^2 $与a互质， a与c互质

同理，b与c互质。

所以只需要枚举所有x, y, 判断一下a, b是否互质，再用并查集求一下联通就可以了

```cpp
#include<bits/stdc++.h>

using namespace std;

typedef long long ll;
#define N 10000005

int n, f[N], ans = 0;

int find(int x)
{
	return (f[x] == x) ? x : f[x] = find(f[x]);
}

int gcd(int x, int y) {return (y == 0) ? x : gcd(y, x % y);}

void connect(int a, int b)
{
	int fx = find(a), fy = find(b);
	if(fx != fy)
	{
		ans--;
		f[fy] = fx;
	}
}

int main()
{
	scanf("%d", &n);
	for(int i = 1; i <= n; i++)
	{
		int x;
		scanf("%d", &x);
		f[x] = x;
	}
	ans = n;
	int maxn = 1e7;
	for(ll y = 1; y <= maxn; y++)
		for(ll x = y + 1; (x * x - y * y <= maxn && 2 * x * y <= maxn); x++)
		{
			ll a = 2 * x * y, b = x * x - y * y, c = x * x + y * y;
			if(gcd(a, b) == 1)
			{
				if(f[a] && f[b])
					connect(a, b);
				if(c <= maxn)
				{
					if(f[a] && f[c])
						connect(a, c);
					if(f[b] && f[c])
						connect(b, c);
				}
			}
		}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 6：题解 CF60D 【Savior】

- 作者：MaxDYF（UID 84832）
- 发布时间：2020-02-04 22:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2rcqanev

这题真的神题，$Google$上竟然一篇题解都没有……

对于$a^2+b^2=c^2$， 当我们取$a=x^2-y^2, b=2xy$时，原式左边变为：

$(x^2-y^2)^2+(2xy)^2 = x^4+2x^2y^2+y^4=(x^2+y^2)^2$

此时$c=x^2+y^2$

也就是说，我们可以枚举$x,y$，当满足其中两个互质时，我们把它们并入同一个集合。

合并集合我们可以用并查集直接搞。

时间复杂度是$O(\sum_{i=1}^{MaxNum}{log(N)\sqrt{i}}) \approx O(MaxNum*log(N)\sqrt{\frac{MaxNum}{2}})$,实际上应该达不到上界，可以通过此题。

```cpp
#pragma GCC optimize(2)
#include <bits/stdc++.h>
using namespace std;
int ans;
// 并查集
int father[(int)1e7 + 10];
int get(int x) 
{
    return father[x] == x ? x : father[x] = get(father[x]);
}
void get_union(int x, int y)
{
    x = get(x);
    y = get(y);
    if(x != y)
    {
        ans--;
        father[x] = y;
    }
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    int n;
    cin >> n;
    for(int i = 1, x; i <= n; i++)
    {
        cin >> x;
        father[x] = x;
    }
    ans = n;
    int max_num = 1e7;
    for(long long y = 1; y <= max_num; ++y)
    {
        for(long long x = y + 1; (x * x - y * y) <= max_num && (2 * x * y) <= max_num; ++x)
        {
            long long a = x * x - y * y, b = 2 * x * y, c = (x * x + y * y);
            if(__gcd(a, b) == 1)
            {
                if(father[a] && father[b])
                    get_union(a, b);
                if(c <= max_num)
                {
                    if(father[a] && father[c])
                        get_union(a, c);
                    if(father[b] && father[c])
                        get_union(b, c);
                }
            }
        }
    }
    cout << ans << endl;
    system("pause");
}
```

---

### 题解 7：题解：CF60D Savior

- 作者：PosVII（UID 271260）
- 发布时间：2025-02-26 22:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qdxggsp3

## 前言

不出意料的话真的应该是退役前的最后一篇题解了。

## 题解

这道题本身比较简单：直接枚举勾股数然后进行联通块计数即可。

关于这道题直接暴力做为什么是对的，可以手动打表发现勾股数对数量大概是 $O(n)$ 级别。如果你做过 [Min25 出的勾股数对计数](https://www.luogu.com.cn/problem/SP19913) 可以直接跑一遍代码发现在 $V \leq 10^7$ 时数对有 $2.3 \times 10^7$ 个。

尝试理解一下它的数量级，我们已知一个结论：

设斜边为 $c$，若

$c = 2^e \prod_{p_i = 4k + 1 } p_i^{k_i} \prod_{p_i = 4k + 3 } p_i^{k_i}$。

它对答案的贡献为 $\frac{\prod_{i}{2k_i + 1} - 1}{2}$。

感性理解一下函数增长的速度，它在 $n$ 较小时候贡献并不大，大概是 $O(n \log \log n)$ 级别。

---

### 题解 8：CF60D

- 作者：hxhhxh（UID 429147）
- 发布时间：2022-02-17 18:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5xmqwxri

## 大意

给定 $ n $ 格子里的 $ n $ 个数，两个格子联通当且仅当两个格子上的数能与另一个正整数形成本原勾股数（三数互质的勾股数），求共有多少个联通块。（所有数各不相同）

## 思路

首先，[~~由百度知~~](https://baike.baidu.com/item/%E5%8B%BE%E8%82%A1%E6%95%B0/2674064)本原勾股数可以表示成 $ (x,y,z) = (n^2-m^2,2nm,n^2+m^2) $，$ (n+m \equiv 1( \bmod 2) \;,\;\gcd(x,y)=1),m < n $ 的形式。

然后，题目里说所有数各不相同，并且 $ a_i \leq 10^7 $，所以可以把所有 $ a_i $ 放在一个`vis`数组里，然后用并查集维护联通块。

记 $ m = \max_{i=1}^n a_i $，对于 $ 2 \leq i \leq 1 $，枚举 $ 1 \leq j < i $，检查 $ (i^2-j^2,2ij,i^2+j^2) $ 是否满足条件，如果满足，将其中 $ \leq m $ 的数分别合并（如果出现过至少两个，把出现过的两两合并）。时间复杂度 $ O(m^2) = O(10^{14}) $，不可能不会`TLE`。

发现对于同样的 $ i $，$ 2ij $ 和 $ i^2+j^2 $ 随着 $ j $ 的增加而单增，所以当 $ 2ij > m $ 且 $ i^2+j^2 > m $ 时就可以不用管了。又因为 $ i^2+j^2-2ij\geq 0 $，所以 $ 2ij \leq i^2+j^2 $，所以只用判断 $ 2ij $ 与 $ m $ 的大小关系。

时间复杂度 $ O(\sum_{i=1}^m \frac{m}{2i} ) \approx O(\frac{1}{4} m \sqrt m) \approx 7.9 \times 10^{9} $，跑不满，能过。

## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,f[10000007],a[1000006],ans,mx;
bool vis[10000007];
int find(const int&x){
	return f[x]==x?x:f[x]=find(f[x]);
}
inline bool ck(const int&a,const int&b){
	return a<=mx&&b<=mx?vis[a]&&vis[b]&&find(a)!=find(b):false;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++) scanf("%lld",&a[i]),vis[a[i]]=true,mx=max(mx,a[i]);
	for(int i=1;i<=mx;i++) f[i]=i;
	for(int i=2;i<=mx;i++){
		for(int j=1;j<i&&2*i*j<=mx;j++){
			if(i*i-j*j>mx) continue;
			int x=2*i*j,y=i*i-j*j,z=i*i+j*j;
			if(__gcd(x,y)!=1) continue;
			if(ck(x,y)){
				f[find(x)]=find(y);
				ans++;
			}
			if(ck(x,z)){
				f[find(x)]=find(z);
				ans++;
			}
			if(ck(y,z)){
				f[find(y)]=find(z);
				ans++;
			}
		}
	}
	cout<<n-ans;
} 
```

---

