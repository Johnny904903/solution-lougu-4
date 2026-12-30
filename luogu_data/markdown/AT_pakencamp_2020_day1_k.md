# AT_pakencamp_2020_day1_k Gcd of Sum

- 难度：提高+/省选−（difficulty=4）
- 标签：最大公约数 gcd
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2020_day1_k

## 题目描述

配点: 500 点

penguinman 拥有一个长度为 $N$ 的数列 $A$，因为数列太长，所以他希望将其压缩成一个长度为 $K$ 的数列。

具体来说，他将数列 $A$ 分割成 $K$ 个连续的子序列 $B_1, B_2, \ldots, B_K$，然后生成一个新的数列 $C$。在数列 $C$ 中，第 $i$ 个元素是子序列 $B_i$ 的所有元素的和。

penguinman 对数列 $X$ 特别感兴趣，因为他觉得数列 $X$ 中的所有元素的最大公约数越大，他会越开心。

通过合理的压缩方法，数列 $C$ 的元素最大公约数的最大可能值是多少？

请计算当 $K=1, 2, \ldots, N$ 时的答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $
> N\\
> A_1 A_2 \ldots A_N
> $

## 输出格式

输出共 $N$ 行，第 $i$ 行表示当 $K=i$ 时的答案。最后需要输出一个换行符。

## 样例

### 样例输入 #1

```text
3
1 2 3
```

### 样例输出 #1

```text
6
3
1
```

### 样例输入 #2

```text
6
10 36 28 91 58 11
```

### 样例输出 #2

```text
234
3
2
2
1
1
```

### 样例输入 #3

```text
10
48 33 57 91 70 63 51 100 300 234
```

### 样例输出 #3

```text
1047
3
3
3
3
3
1
1
1
1
```

## 提示

- $1 \leq N \leq 2000$
- $1 \leq A_i \leq 10^9$

 **本翻译由 AI 自动生成**

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_pakencamp_2020_day1_k Gcd of Sum

- 作者：yuchanxianqwq（UID 1011568）
- 发布时间：2026-07-25 17:16
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hhczmcwa

## 做题感悟

伪入题目。卡了我半个小时。展示急剧降低的水平。对不起同学们，我不应该拉低全校平均水平。

## 析

先来看一个假做法。

::::error[蛙哥最开始的做法]

动态规划。不妨设 $f_{i ,j}$ 表示前 $i$ 个位置划分成 $j$ 段的价值。

抛开时间复杂度（$O(n ^ 3 \log n)$）不看，这个看上去很对。

事实上，时间复杂度并不是主要矛盾：用二进制 $gcd$ 并剪枝可以在学校机子上面跑过去。

其实问题出在这里：局部最佳加上最佳决策并不一定可以合成全局最佳。

请看这组数据：

```cpp
5
6 1 1 34 6
```
考虑划分三段。显然是 $\gcd (6 ,(1 + 1 + 34) ,6) = 6$ 最佳。

考虑前缀两端最佳决策。算出来 $\max (\gcd (6 ,1 ,41) ,\gcd (6 ,2 ,40) ,\gcd (7 ,35 ,6)) = 2$ 欠佳。

于是它假掉了。

::::

其实是有正确做法的。

考虑枚举答案 $ans$，然后确定位置（满足此答案时划分的段数）。注意到整个序列会被划分成几个均符合某条件的段。具体地，有：

若你划分了 $m$ 段，设第 $i$ 段左端点为 $l_i$，右端点为 $r_i$。

则有：

$\forall i \in \Z \land 1 \le i < m$ 有 $l_{i + 1} = r_i + 1$。这个代表所有段龙状顺次相连。

$ans = \gcd_{i = 1} ^ m \sum_{j = l_i} ^ {r_i} a_j$。这个是答案恰好可以被凑出来。

我们把第二个条件弱化为 $\forall i \in \Z \land 1 \le i < m$ 有 $ans \mid \sum_{j = l_i} ^ {r_i} a_j$。这里删去了最大化的条件。

然后就可以推出 $ans \mid \sum_{j = 1} ^ {n} a_j$。

推知 $ans$ 共有 $O (\sqrt {\sum a_i})$ 个。

::::success[这里的分析]

对于一个数 $n$，分析它因数的数量。考虑分成 $p < \sqrt {n}$（情况甲），$p = \sqrt {n}$（情况乙），$p > \sqrt {n}$（情况丙） 以分析。

> 甲：至多只有 $O (\sqrt {n})$ 个整数，由于整除与否的制约，因数会更稀。

> 乙：至多一个，显然啊。

> 丙：这里的因数与甲有双射，可以选择一个并匹配相乘以得到 $n$。

得证。 

::::

第二个条件其实是繁难而用处不大的。我们直接使用弱化版条件，枚举答案进行计算。计算时先对第一个位置开一段，动态维护段内元素和对当前答案取模的余数。逢为 $0$ 即新开一段，否则继续累加。

对于一个位置，尽管它答案的因数会被统计，但是它自身也会被统计。这样便覆盖了过小的答案。我们又发现，对于一个答案的划分，我们总可以通过合并相邻段，以减小划分段数。

刚刚的做法一定是最优的，毕竟这个区间划分问题局部最佳加最佳决策可以保证推出全局最佳。留着模意义下和为 $0$ 的区间而不新开一段无异于等待辞旧迎新。

然后做完了。时间复杂度为 $O (n \sqrt {\sum a_i})$。严重跑不满就对了。

## 码

::::info[Code]

```cpp
#include<bits/stdc++.h>
#define int long long
#define y1 qht_yjx
#define hash ZhaoAk
#define maxn 2005
#define mod 998244353
#define endl "\n"
#define nullptr 0
#define I ios::sync_with_stdio (nullptr);
#define AK cin.tie (nullptr);
#define CSP cout.tie (nullptr);


using namespace std;


int gcd (int a ,int b)
{
	if (a == 0 || b == 0)
		return 0;
    int az = __builtin_ctz (a) ,bz = __builtin_ctz (b);
    int z = min (az ,bz);
    int dif;
    b >>= bz;
    while (a)
    {
        a >>= az;
        dif = b - a;
        az = __builtin_ctz (dif);
        if (a < b)
            b = a;
        a = abs (dif);
    }
    return b << z;
}


int n ,a[maxn] ,ans[maxn] ,sum;


vector <int> vec;


void leishi () {return ;}


signed main()
{
	I AK CSP
	
	freopen ("aggravate.in" ,"r" ,stdin);
	freopen ("aggravate.out" ,"w" ,stdout);
	
	cin >> n;
	for (int i = 1 ;i <= n ;i ++)
		cin >> a[i] ,sum += a[i];
	for (int i = 1 ;i * i <= sum ;i ++)
		if (sum % i == 0)
			vec.push_back (sum / i) ,vec.push_back (i);
	sort (vec.begin () ,vec.end ());
	for (int pos = 0 ;pos < vec.size () ;pos ++)
	{
		int pts = 0 ,cur = 0;
		int ys = vec[pos];
		for (int i = 1 ;i <= n ;i ++)
		{
			cur = (cur + a[i]) % ys;
			pts += (int) (! cur);
		}
		ans[pts] = max (ys ,ans[pts]);
//		cout << ys << " " << pts << endl;
	}
	for (int i = n ;i ;i --)
		ans[i] = max (ans[i] ,ans[i + 1]);
	for (int i = 1 ;i <= n ;i ++)
		cout << ans[i] << endl;
	
	return !!!!! ("ShZhao" && "SHzhao");
}
//Code by Lyyq.
//wage.

```


::::

---

### 题解 2：题解：AT_pakencamp_2020_day1_k Gcd of Sum

- 作者：concertb（UID 744251）
- 发布时间：2026-03-22 19:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6akmf0jf

这么一眼的题我都没做出来。。。我将成为最强奶龙。。。

### 解法

令 $S=\sum a_i (S \le 2 \times 10^{12})$，显然答案一定是 $S$ 的因数，直接枚举所有因数即可，因数个数最多 $O(\sqrt S)$ 个，而且绝对跑不满。

对于一个确定的答案 $P$，它能得到的最大 $K$ 是可以 $O(n)$ 算的。具体的：将前缀和对 $P$ 取模，和最后一个数同余的数个数就是最大 $K$。

最后直接做后缀最大值即可。

### Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e3+5;
int n,m;
int a[N];
int sum[N];
vector<int> v;
int ans[N];
signed main(){
//	freopen("gcd.in","r",stdin);
//	freopen("gcd.out","w",stdout);
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	for(int i=1;i<=n;i++)
		sum[i]=sum[i-1]+a[i];
	m=sum[n];
	for(int i=1;i*i<=m;i++){
		if(m%i)	continue;
		v.push_back(i);
		if(i*i!=m)	v.push_back(m/i);
	}
	for(int p:v){
		int mx=0;
		for(int i=1;i<=n;i++)
			if(sum[n]%p==sum[i]%p)	mx++;
		ans[mx]=max(ans[mx],p);
	}
	for(int i=n;i>=1;i--)
		ans[i]=max(ans[i],ans[i+1]);
	for(int i=1;i<=n;i++)
		cout<<ans[i]<<'\n';
	return 0;
}
```

### 加强版

考虑若该序列是环该怎么做。

同样枚举答案，但这次对所有同余组取最大值，即是 $K$。

```cpp
	for(int p:v){
		s.clear();
		for(int i=1;i<=n;i++)
			s[sum[i]%p]++;
		int mx=0;
		for(map<int,int>::iterator it=s.begin();it!=s.end();it++)
			mx=max(mx,it->second);
		ans[mx]=max(ans[mx],p);
	}
```

---

### 题解 3：AT_pakencamp_2020_day1_k Gcd of Sum题解

- 作者：zpy12345（UID 920886）
- 发布时间：2026-07-25 19:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/oorwbzw8

我们可以发现几个简单的小性质：

1. 最终的答案一定是 $\sum_{i=1}^{N} A_i$ 的约数。
2. 假设最后的答案是 $g$，我们先对 $A$ 做一下前缀和 $s$，由于答案要划分成若干连续子序列，所以一定存在若干个 $i$ 使得 $g|s_i$，这些位置都是可以作为划分点的。显然，如果存在 $k$ 个划分点，则我们可以将序列划分至多 $k+1$ 份，少于 $k+1$ 份也一定是可以划分出来的。

于是我们枚举 $\sum_{i=1}^{N} A_i$ 的约数 $g$，对于每个约数扫一遍序列求出划分点的数量 $k$，对于 $1$ 到 $k$ 的答案全部对 $g$ 取 $\max$ 即可。

时间复杂度 $O(\sqrt{M} N)$，其中 $M=\sum_{i=1}^{N} A_i$。不过显然 $M$ 的约数不会很多，这个是跑不满的。

---

### 题解 4：题解：AT_pakencamp_2020_day1_k Gcd of Sum

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-07-25 19:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cv4s25na

::::info[闲话]
NOIP 模拟赛 T1。赛时饭堂了，没看出如何求划分为若干个和为 $k$ 的倍数的子序列该怎么 $O(n)$ 求，遂使用 $O(n^2)$ 暴力 DP，喜提 TLE。
::::

首先有一种想法是错误的，直接 DP 划分的最大公约数。这样状态转移的时候之前的最大公约数**不一定**是最优的，所以你需要记录之前的所有约数，然后你发现时间复杂度变成和 $V$ 相关的了。

想到一个常用的技巧：假如一个值不容易计算，那么，**枚举**它。我们想想，到底有哪些数可能成为解呢？首先，假如这个数不是序列和的约数，那么肯定不能成为解，不然你怎么划分都不会划分出若干个它的倍数。这样问题就变得好做许多了，因为 $1\sim 2\times10^{12}$ 中约数个数最多的数才六千多个。

然后注意到一件事情：假如可以划分出 $k$ 段 $x$ 的倍数，那么划分出 $k-1$ 段 $x$ 的倍数是肯定可行的，因为你可以合并相邻的两段。因此只需要求出每一个约数的**最大**划分段数即可。然后对于答案序列更新 $1$ 到这个划分段数的每一个点。

然后就有一个经典结论了：序列前缀和模 $x$ 等于 $0$ 的数量就是**划分段数**，因为可以从每一个前缀和后面切开，而且这样一定是最优的。那么这一段时间复杂度为 $O(n)$。所以总时间复杂度 $O(n\sigma(nV))$，其中 $\sigma(x)$ 表示 $x$ 的约数个数。代码很好写。

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;

const int N = 2000 + 5;
int n, a[N], sum, pre[N], cq[N];

void solve(int x) {
	int cnt = 0;
	for(int i = 1; i <= n; i ++ ) if(pre[i] % x == 0) cnt ++ ;
	for(int i = cnt; i >= 1; i -- ) cq[i] = max(cq[i], x);
}

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; i ++ ) {
		cin >> a[i];
		sum += a[i];
		pre[i] = pre[i - 1] + a[i];
	}
	for(int i = 1; i * i <= sum; i ++ ) {
		if(sum % i == 0) {
			solve(i);
			solve(sum / i);
		}
	}
	for(int i = 1; i <= n; i ++ ) cout << cq[i] << endl;
	return 0; 
}
```

---

### 题解 5：题解：AT_pakencamp_2020_day1_k Gcd of Sum

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-07-25 16:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2pkqadkk

模拟赛 T1。没做出来严肃记录。

完了完了，我已没招。竟然连 $\gcd(x,y)\mid x+y$ 这个怎么证还要问同学，赛时没瞪出来。我是 fvv。

这个显然是正确的。设 $\alpha=\gcd(x,y),x=u\alpha,y=v\alpha$。那显然 $\alpha \mid (u+v)\alpha$。

那么考虑这个东西也是类似，运用上面结论，考虑合并过程，然后就有：$\forall 1\le k\le n,ans(k)\mid \sum_{i=1}^na_i$。

枚举 $\sum_{i=1}^na_i$ 的因子 $s$，相当于固定答案为 $s$，要求出最大的 $k$。显然是每凑够 $s$ 的倍数就开新的一段。

可是还有些位置没有答案或并非最优。注意到答案具有单调性。直接继承后缀 $\max$ 即可。


复杂度显然是 $O\left(\sqrt {\sum_{i=1}^na_i}+n\cdot d\left(\sum_{i=1}^na_i\right)\right)$。存在[图片](https://cdn.luogu.com.cn/upload/image_hosting/z90j9o5f.png)可以显示，$\forall 1\le N\le 10^{12},d(N)\le 6720$。差不多是这个数量级，所以完全可过。
:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=2010;
#define int long long
int sum=0,n,a[maxn],pre[maxn],ans[maxn];
int gcd_(int a,int b){
	if(b==0)return a;
	return gcd_(b,a%b);
}
#define endl '\n'
int solve(int d){//给答案，求最大的k
	int k=0;
	for(int i=1;i<=n;i++)k+=!(pre[i]%d);
	return k;
}
void chkmax(int &x,int y){
	x=max(x,y);
}
signed main(){
	// freopen("aggravate.in","r",stdin);
	// freopen("aggravate.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		sum+=a[i];
		pre[i]=pre[i-1]+a[i];
	}
	for(int d=1;d*d<=sum;d++){
		if(sum%d)continue;
		chkmax(ans[solve(d)],d);
		chkmax(ans[solve(sum/d)],sum/d);
	}
	for(int i=n;i>=1;i--)ans[i]=max(ans[i],ans[i+1]);
	for(int i=1;i<=n;i++)cout<<ans[i]<<endl;
	return 0;
}
```
:::

---

### 题解 6：题解：AT_pakencamp_2020_day1_k Gcd of Sum

- 作者：xcb__fhuHGFgf56454（UID 1971739）
- 发布时间：2026-07-25 16:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xkx0u8s5

[题目传送门](https://www.luogu.com.cn/problem/AT_pakencamp_2020_day1_k)

---
很明显可以猜到，最大公因数一定是 $sumA$ 的因数。

:::success[证明其实很简单]
设我们把原数列分成了 $C_1,C_2,\dots,C_k$ 共 $k$ 个部分，我们设 $g=\gcd(C_1,C_2,\dots,C_k)$，我们可以知道 $g|C_1,g|C_2,\dots,g|C_k$，因此 $g|C_1+C_2+\dots+C_k$，即 $g|sumA$。
:::

另外我们注意到输出是单调不递增的，因此我们可以从大到小枚举 $sumA$ 的因数。

那么我们该怎么求一个因数可以分出多少的区间呢？

注意到题目要求分为连续子序列（~~我不会告诉你我没看到连续导致我卡了一个小时~~），因此考虑前缀和。

我们分为的每个区间都要是 $g$ 的倍数，我们可以统计有多少个位置的前缀和是 $g$ 的倍数。这是因为如果 $(0,L]$ 和 $(0,R]$ 的和都是 $g$ 的倍数，那么 $(L,R]$ 也是 $g$ 的倍数。

假设有 $cnt$ 个位置的前缀和是 $g$ 的倍数，这说明答案是 $g$ 的 $K$ 一定满足 $1\le K\le cnt$。因为我们从大到小枚举因数，因此只需要向前赋值到已经赋值过的地方就可以了。

:::info[代码]
```
#include<bits/stdc++.h>
#define int long long
#define il inline
#define fi first
#define se second
#define y1 Y1
#define For(a,b,c) for(int (a)=(b);(a)<=(c);(a)++)
#define For_(a,b,c) for(int (a)=(b);(a)>=(c);(a)--)
#define fr(x) freopen(x".in","r",stdin);freopen(x".out","w",stdout);
#ifdef ONLINE_JUDGE
#define gc() getchar_unlocked()
#define pc(x) putchar_unlocked(x)
#else
#define gc() getchar()
#define pc(x) putchar(x)
#endif
using namespace std;using ull=unsigned long long;using i128=__int128;using db=double;using PII=pair<int,int>;const db eps=1e-9;
const int INF=0x3f3f3f3f3f3f3f3f,MOD=1000000007,MOD1=998244353,MOD2=1004535809,MOD3=469762049,G=3;
il void read(signed& x){x=0;int f=1;char ch=gc();while(!isdigit(ch)&&ch!=EOF)f=ch=='-'?-1:1,ch=gc();while(isdigit(ch))x=(x<<1)+(x<<3)+(ch^48),ch=gc();x=f==-1?-x:x;}
il void write(signed x){if(x<0) pc('-'),x=-x;char ch[10];int len=0;if(x==0) ch[len++]='0';while(x>0) ch[len++]=x%10+'0',x/=10;for(int i=len-1;i>=0;i--) pc(ch[i]);}
il void read(int& x){x=0;int f=1;char ch=gc();while(!isdigit(ch)&&ch!=EOF)f=ch=='-'?-1:1,ch=gc();while(isdigit(ch))x=(x<<1)+(x<<3)+(ch^48),ch=gc();x=f==-1?-x:x;}
il void write(int x){if(x<0) pc('-'),x=-x;char ch[20];int len=0;if(x==0) ch[len++]='0';while(x>0) ch[len++]=x%10+'0',x/=10;for(int i=len-1;i>=0;i--) pc(ch[i]);}
il void read(ull& x){x=0;char ch=gc();while(!isdigit(ch)&&ch!=EOF)ch=gc();while(isdigit(ch))x=(x<<1)+(x<<3)+(ch^48),ch=gc();}
il void write(ull x){char ch[21];int len=0;if(x==0) ch[len++]='0';while(x>0) ch[len++]=x%10+'0',x/=10;for(int i=len-1;i>=0;i--) pc(ch[i]);}
il void read(bool& x){char ch=gc();while(ch!='0'&&ch!='1'&&ch!=EOF)ch=gc();x=(ch=='1');};
il void write(bool x){putchar(x^48);}
il void read(i128& x){x=0;int f=1;char ch=gc();while(!isdigit(ch)&&ch!=EOF) f=ch=='-'?-1:1,ch=gc();while(isdigit(ch)) x=(x<<1)+(x<<3)+(ch^48),ch=gc();x=f==-1?-x:x;}
il void write(i128 x){if(x<0) pc('-'),x=-x;char ch[40];int len=0;if(x==0) ch[len++]='0';while(x>0) ch[len++]=x%10+'0',x/=10;for(int i=len-1;i>=0;i--) pc(ch[i]);}
il void read(string& x){x="";char ch=gc();while((ch==' '||ch=='\t'||ch=='\n')&&ch!=EOF) ch=gc();while(ch!='\n'&&ch!='\t'&&ch!=' '&&ch!=EOF)x+=ch,ch=gc();}
il void readl(string& x){x="";char ch=gc();while(ch=='\n'&&ch!=EOF) ch=gc();while(ch!='\n'&&ch!=EOF) x+=ch,ch=gc();}
il void write(string x){for(char c:x) pc(c);}il void write(const char* s){while(*s) pc(*s++);}
il void read(char& x){x=gc();while((x==' '||x=='\n'||x=='\t')&&x!=EOF) x=gc();}
il void write(char ch){pc(ch);}il void end(){pc('\n');}il void end_(){pc(' ');}
template<typename T,typename... Args> il void read(T& x,Args&... args){read(x);read(args...);}
template<typename T,typename... Args> il void write(T x,Args... args){write(x);write(args...);}
//-------------------------------------我是分割线------------------------------------------------------------------------------
int n,a[2010],qzh[2010],suma,ans[2010];
vector<int>p; // suma 的所有因数
signed main(){
	read(n);
	For(i,1,n){
		read(a[i]);
		suma+=a[i];
		qzh[i]=qzh[i-1]+a[i];
	}
	for(int i=1;i*i<=suma;i++){
		if(suma%i==0){
			p.push_back(i);
			if(i*i!=suma) p.push_back(suma/i);
		}
	}
	sort(p.rbegin(),p.rend()); // 从大到小
	for(auto q:p){
		int cnt=0;
		For(i,1,n){
			if(qzh[i]%q==0){
				cnt++;
			}
		}
		For_(i,cnt,1){
			if(!ans[i]){
				ans[i]=q;
			}
			else break; //前面都填了
		}
	}
	For(i,1,n){
		write(ans[i]),end();
	}
	return !"I'm xcb";
}

```
:::

---

### 题解 7：题解：AT_pakencamp_2020_day1_k Gcd of Sum

- 作者：Bestart（UID 1062290）
- 发布时间：2026-07-25 16:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gagd1bhz

把连续的子序列看成子序列的说是。

---

记 $d = \gcd(C_1,C_2,\cdots,C_K)$。容易发现 $\forall i\in [1,K],\ d\mid C_i$。

将 $C_i$ 求和，得到一个有点弱的限制：$d\mid\sum_{i=1}^N A_i$。

所以 $d$ 一定是 $\sum_{i=1}^N A_i$ 的因数，而这样的 $d$ 一共只有 $\tau\left(\sum_{i=1}^N A_i\right)=O\left(\sqrt{2\times10^{12}}\right)=O\left(10^6\right)$ 个，同时严重不满，于是考虑枚举 $d$。

对于一个二元组 $(K,d)$，记 $p(K,d)$ 表示该二元组是否满足条件。我们可以合并相邻两个 $C_i$，从而减少 $K$ 的值。也就是说，存在布尔关系的传递式 $p(K,d) \longmapsto p(K-1,d)$。

于是，我们只需要对于每一个 $d$，求出满足条件的最大的 $K$，然后算一遍后缀最大值即可。

由于这里是连续子序列（即子串），所以可以做一遍前缀和然后差分得到子串和。

记 $S_n = \sum_{i=1}^nA_i$ 则 $\sum_{i=l}^rA_i=S_r-S_{l-1}$。同时记划分子串的区间分别为 $(L_i,R_i]$，则限制条件 $d\mid C_i$ 就变成了 $d\mid (S_{R_i}-S_{L_i})\Longrightarrow S_{R_i}\equiv S_{L_i}\pmod d$。

因为有 $L_1=0$（第一个子串从头开始），所以 $S_{R_1}\equiv S_{L_1}=0\pmod d$。又因为 $L_{i-1}=R_i$，所以传递得到 $S_{R_i}\equiv 0\pmod d$，从而 $K$ 的最大值为 $S$ 数组中模 $d$ 为 $0$ 的个数。

时间复杂度：$O\left(n\times \tau\left(\sum_{i=1}^NA_i\right)\right)$。

---

引用一下 [035966_L3](https://www.luogu.com.cn/user/365654) 写的[文章](https://www.luogu.com.cn/article/fiiupd0a)里面的这个图片：

![](https://cdn.luogu.com.cn/upload/image_hosting/z90j9o5f.png)

知道当 $n\lt 10^{13}$ 时，$d(n)\lt10752$。于是我们确保了我们复杂度的正确性。

:::success[代码]

[ATcoder 提交记录](https://atcoder.jp/contests/pakencamp-2020-day1/submissions/77802619)。

```cpp
/*

Start Code At 2026/7/25 7:59:11 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf , 1 , fread_cnt , stdin) , p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db    = double ;
using i128  = __int128 ;
using ll    = long long ;
using ldb   = long double ;
using uint  = unsigned int ;
using ui128 = unsigned __int128 ;
using ull   = unsigned long long ;

#define inline
//#define int long long

mt19937 rnd( chrono :: system_clock :: now() .time_since_epoch() .count() ) ;

const uint fread_cnt = 1 << 20 | 10 ;
const uint mod = 998244353 ;
const uint MN = 2e3 + 10 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template <typename T = int>
inline T read()
{
	bool f = 0 ;  T x = 0 ;  char ch = gc() ;
	
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	
	return f ? -x : x ;
}


uint n , a[MN] , cnt ;
ull s[MN] , p[MN] , b[MN] , res[MN] ;

inline void work (ull x) 
{
	for(ull i = 1 ; i*i <= x ; ++ i) 
	{
		if(x % i == 0) 
		{
			p[++ cnt] = i ;
			if(x != i*i)  p[++ cnt] = x/i ;
		}
	}
}


inline bool solve()
{
	
	cin >> n ;
	for(uint i = 1 ; i <= n ; ++ i)  cin >> a[i] , s[i] = s[i-1]+a[i] ;
	work(s[n]) ;
	for(uint i = 1 ; i <= cnt ; ++ i) 
	{
		uint tot = 0 ;
		for(uint j = 1 ; j <= n ; ++ j)  tot += s[j]%p[i]==0 ;
		res[tot] = max(res[tot] , p[i]) ;
	}
	for(uint i = n ; i >= 1 ; -- i)  res[i] = max(res[i] , res[i+1]) ;
	for(uint i = 1 ; i <= n ; ++ i)  cout << res[i] << '\n' ;
	
	return 0 ;
}

signed main()
{
//	freopen("aggravate.in" , "r" , stdin) ;
//	freopen("aggravate.out" , "w" , stdout) ;
	
	cin.tie(0) -> sync_with_stdio(0) ;
	
//	system("fc aggravate.out aggravate3.ans") ;
	
//	int t = 1 ;   cin >> t ;   while(t --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}
```

:::

:::info[短小精悍版]

```cpp
#include <bits/stdc++.h>
using namespace std ;
const int MN = 2e3 + 10 ;
int n , a[MN] , cnt ;
long long s[MN] , p[MN] , b[MN] , res[MN] ;
signed main() {
	cin.tie(0) -> sync_with_stdio(0) ;
	cin >> n ;
	for(int i = 1 ; i <= n ; ++ i)  cin >> a[i] , s[i] = s[i-1]+a[i] ;
	for(long long i = 1 ; i*i <= s[n] ; ++ i)  if(s[n] % i == 0) {
		p[++ cnt] = i ;
		if(s[n] != i*i)  p[++ cnt] = s[n]/i ;
	}
	for(int i = 1 ; i <= cnt ; ++ i) {
		int tot = 0 ;
		for(int j = 1 ; j <= n ; ++ j)  tot += s[j]%p[i]==0 ;
		res[tot] = max(res[tot] , p[i]) ;
	}
	for(int i = n ; i >= 1 ; -- i)  res[i] = max(res[i] , res[i+1]) ;
	for(int i = 1 ; i <= n ; ++ i)  cout << res[i] << '\n' ;
	return 0 ;
}
```

:::

---

