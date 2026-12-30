# AT_agc047_a [AGC047A] Integer Product

- 难度：提高+/省选−（difficulty=4）
- 标签：数论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc047_a

## 题目描述

给定 $N$ 个实数 $A_1,\ A_2,\ \ldots,\ A_N$。请你求出满足 $A_i \cdot A_j$ 为整数的所有下标对 $(i,\ j)$（$i < j$）的个数。

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

输出满足 $A_i \cdot A_j$ 为整数的下标对 $(i,\ j)$（$i < j$）的个数。

## 样例

### 样例输入 #1

```text
5
7.5
2.4
17.000000001
17
16.000000000
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
11
0.9
1
1
1.25
2.30000
5
70
0.000000001
9999.999999999
0.999999999
1.000000001
```

### 样例输出 #2

```text
8
```

## 提示

## 限制条件

- $2 \leq N \leq 200\,000$
- $0 < A_i < 10^4$
- $A_i$ 的小数部分位数不超过 $9$。

## 样例解释 1

使得乘积为整数的下标对有以下 $3$ 个：

- $7.5 \cdot 2.4 = 18$
- $7.5 \cdot 16 = 120$
- $17 \cdot 16 = 272$

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_agc047_a

- 作者：Hisaishi_Kanade（UID 575994）
- 发布时间：2022-11-26 16:13
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/hugoka94

思路和标程类似，但是没用 `map`。

首先 $n^2$ 暴力显然~~不过我不敢保证你会不会被卡掉精度~~

看到数据范围果断想低于 $n^2$ 的做法。

小数点后不超过 $9$ 位，这能给我们什么启示？

将每个 $A_i$ 乘上 $10^9$，记为 $B_i$。容易发现若 $A_i\times A_j$ 为整数，$10^{18}\mid B_i\times B_j$。

而小学数学告诉我们，若一个数有 $m$ 个因子 $2$，$n$ 个因子 $5$，它末尾零的个数为 $\min(m,n)$。

标程使用 `map`，但是实际上这个数字并不大，直接用桶记录。

```cpp
#include <map>
#include <stdio.h>
long long f[50][50];
int n,i,j,p,q,cnt1,cnt2;
long long mid,res;
long double x;
int main()
{
	scanf("%d",&n);
	for(i=1;i<=n;++i)
	{
		cnt1=cnt2=0;
		scanf("%Lf",&x);
		mid=(long long)(x*1000000000+0.5);
		while(mid%2==0)
		{
			++cnt1;
			mid/=2;
		}
		while(mid%5==0)
		{
			++cnt2;
			mid/=5;
		}
		++f[cnt1][cnt2];
	}
	for(i=18;i<=90;++i)
	{
		for(j=18;j<=90;++j)
		{
			for(p=0;p<45&&p<=i;++p)
			{
				for(q=0;q<45&&q<=j;++q)
				{
					if(i-p>44||j-q>44)
						continue;
					if(i!=2*p||j!=2*q)
						res+=f[p][q]*f[i-p][j-q];
					else
						res+=f[p][q]*(f[p][q]-1);
				}
			}
		}
	}
	printf("%lld",res>>1);
	return 0;
}
```
- - -

写挂时参考了[网上题解](https://www.codeleading.com/article/14394608618/)和[官方题解](https://atcoder.jp/contests/agc047/editorial/36)。

表示膜拜。

---

### 题解 2：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：suzhikz（UID 800499）
- 发布时间：2025-01-13 19:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/6xnf05tl

套路数学题。

首先小数非常糖，肯定直接把他变成整数，直接乘上 $10^9$ ，注意这里要手写快读，不然你的精度将会掉光光。

然后想要把小数变成整数就是要乘 $10$，所以我们把每个数分解质因数，看 $2$ 和 $5$ 的因数，如果两个数的 $2$ 的因数个数和和 $5$ 的因数个数和的最小值大于等于 $18$，我们就能把这玩意变回整数。

开个桶记一下即可，好写又好调。

记得手写快读，否则精度掉光光。

记得手写快读，否则精度掉光光。

记得手写快读，否则精度掉光光。

---

### 题解 3：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：CharlieCai（UID 566356）
- 发布时间：2025-11-24 15:10
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/8ghrlh4i

由于小数点后不超过 $9$ 位，所以在输入时给每个 $A_i$ 乘上 $10^9$ 并记为 $B_i$，这样问题就转换成了对于每个 $a_i$，有多少个 $j$ 满足 $j<i$ 且 $10^{18}\mid B_j \times B_i$。记 $B_i$ 分解质因数后有 $a_i$ 个因子 $2$，有 $b_i$ 个因子 $5$，显然上述要求就是 $a_j+a_i\ge 18$ 且 $b_j+b_i \ge 18$。所以对于 $B_i$ 可能的 $j$ 必须满足 $a_j\ge \max(0,18-a_i)$ 且 $b_j\ge \max(0,18-b_i)$。使用二维树状数组维护和计算即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define M 65
#define N 200005
using namespace std;
const int inf=1e18,sj=1e9,m=M-5;
int n,a[N],tree[M][M],ans;
int lb(int x){
	return x&(-x);
}
void add(int x,int y){
	for(int i=x;i<=m;i+=lb(i)){
		for(int j=y;j<=m;j+=lb(j)){
			tree[i][j]++;
		}
	}
}
int que(int x,int y){
	int tans=0;
	for(int i=m;i;i-=lb(i)){
		for(int j=m;j;j-=lb(j)){
			tans+=tree[i][j];
		}
	}
	for(int i=x-1;i;i-=lb(i)){
		for(int j=m;j;j-=lb(j)){
			tans-=tree[i][j];
		}
	}
	for(int i=m;i;i-=lb(i)){
		for(int j=y-1;j;j-=lb(j)){
			tans-=tree[i][j];
		}
	}
	for(int i=x-1;i;i-=lb(i)){
		for(int j=y-1;j;j-=lb(j)){
			tans+=tree[i][j];
		}
	}
	return tans;
}
signed main(){
//  freopen("integer.in","r",stdin);
//	freopen("integer.out","w",stdout);
	scanf("%lld",&n);
	for(int i=1;i<=n;i++){
		double tx;scanf("%lf",&tx);
		for(int j=1;j<=9;j++)tx*=10;
		int x=tx+0.5;int ta=0,tb=0;
		//cout<<x<<"\n";
		while(x%2==0)ta++,x/=2;
		while(x%5==0)tb++,x/=5;
		//cout<<ta<<' '<<tb<<"\n";
		int qa=max(0ll,18-ta),qb=max(0ll,18-tb);
		ans+=que(qa+1,qb+1);
		add(ta+1,tb+1);
	}
	printf("%lld\n",ans);
	return 0;
}

```

---

### 题解 4：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：JDBieber（UID 1405709）
- 发布时间：2024-07-30 15:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zk0r1eek

- 先将小数转成整数，再算这个整数有几个因数 $2$ 和因数 $5$，用 $flag$ 标记好这个小数有多少个因数 $2$ 和因数 $5$，负数也是一样的。

 - 本题数据只有 $10^4$，可以过。（**注意要开 long long**）


# 代码：

```cpp

# include<bits/stdc++.h>
using namespace std;
const int N = 10e5+5; 
long long n;
string s[N];
long long num_5[N],num_2[N];
pair<int,int> find(string s){
	long long len=s.size();
	long long id=0;
	bool flag=true;
	for (long long i=0;i<len;++i)
	{
		if (s[i]=='.')
		{
			flag=false;
			id=i;
			break;
		}
	}
	if (flag!=0) 
	    if (flag) return make_pair(0,s.size() - 1);
	for (long long i = len - 1;i >= 0;i--){
		if (s[i]!='0') return make_pair(id,i);
		if (s[i]=='.') return make_pair(0,i-1);
	}
}
long long get_num(string s,long long ky){
	long long num=0;
	for (long long i=0;i<=ky;++i){
		if (s[i]!='.') num=num*10+(s[i]-'0');
	}
	return num;
}
long long a[2*50+5][2*50+5];
int main(){
	cin>>n;
	long long zheng=0;
	for (long long i=1;i<=n;++i)
	{
		cin>>s[i];
		pair<int,int> find_i=find(s[i]); 
		if (find_i.first==0) zheng++;
		long long ky=find_i.second-find_i.first;
		if (find_i.first == 0)ky=0;
		long long num = get_num(s[i],find_i.second);
		num_2[i]-=ky;num_5[i]-=ky;
		while (num%5==0) num/=5,num_5[i]++;
		while (num%2==0) num/=2,num_2[i]++;
		a[num_5[i]+50][num_2[i]+50]++;
	}
	long long sum(0);
	long long ans(0);
	for (long long i=0;i<=2*50;++i)
	{
		for (long long j=0;j<=2*50;j++)
		{
			for (long long k=2*50-i;k<=2*50;k++)
			{
				for (long long l=2*50-j;l<=2*50;l++){
					
					if(i==k&&j==l)
					{
						sum+=a[i][j]*(a[i][j]-1)/2;
						continue;
					}
					sum+=a[i][j]*a[k][l];
					ans+=a[i][j]*a[k][l];
				}
			}
		}
	}
	std::cout<<sum-ans/2<<endl;
}

谢谢审核的管理员，您辛苦了！

---

### 题解 5：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：xlhl（UID 761196）
- 发布时间：2025-11-24 22:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xmlarl9e

赛时想到的一个做法（时间复杂度比较劣但是挺好想，题解区好像还没有相同的做法）。

首先把读入的数据表示成分数形式，可以用字符串避免爆精度。发现分子、分母只用留下因子 $2$ 和 $5$，其他的没法抵消别的分母没有用。现在每个数都被表示成了 $\dfrac{2^x5^y}{2^a5^b}$ 的形式。

考虑最暴力的做法，直接对于每个数 $\dfrac{2^x5^y}{2^a5^b}$ 枚举有多少个 $\dfrac{2^i5^j}{2^n5^m}$ 满足 $a \le i,b \le j,n \le x,m \le y$，记录一下 $gs_{a,b,x,y}$ 表示 $\dfrac{2^x5^y}{2^a5^b}$ 出现的次数就可以了。

这样时间复杂度为 $O(n \log^4V)$，其中 $V$ 是变成分数后分子、分母的最大值，肯定无法通过。

这种暴力的询问与修改时间复杂度极不均衡，询问是 $O(\log^4V)$，修改却是 $O(1)$。

考虑均衡时间复杂度，记 $gs_{a,b,i,j}$ 表示满足 $x \ge i,y \ge j$ 的 $\dfrac{2^x5^y}{2^a5^b}$ 的个数。这样查询时，我们只用枚举 $a \le i,b \le j$，修改时，我们只用枚举 $i \le x,j \le y$。时间复杂度就是 $O(n \log^2V)$。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
int n;
string s;
int ans,gs[50][25][50][25];
void solve(string s,int &x,int &y){
	y=1,x=0;
	int fl=0;
	for(int i=0;i<s.size();i++){
		if(fl==1) y*=10;
		if(s[i]=='.') fl=1;
		else x=x*10+(s[i]-'0');
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>s;
		int x,y;
		solve(s,x,y);
		int g=__gcd(x,y),tmp,nx=1,ny=1,xa=0,xb=0,ta=0,tb=0;
		x/=g,y/=g,tmp=y;
		while(x%2==0) x/=2,nx*=2,xa++;
		while(x%5==0) x/=5,nx*=5,xb++;
		while(tmp%2==0) tmp/=2,ta++;
		while(tmp%5==0) tmp/=5,tb++;
		for(int j=0;j<=xa;j++)
		  for(int k=0;k<=xb;k++)
		  	ans+=gs[j][k][ta][tb];
		for(int j=0;j<=xa;j++)
		  for(int k=0;k<=xb;k++)
		  	gs[ta][tb][j][k]++;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 6：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：Soviet_Onion（UID 1022744）
- 发布时间：2025-02-07 21:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j28qqx84

## [AGC047A] Integer Product 题解
### Solution
首先两个 $9$ 位的实数相乘，肯定会出现精度误差。

像[这道题](https://www.luogu.com.cn/problem/P8972)一样，由于题目保证小数位最多为 $9$，我们考虑将所有的小数 $a_i$ 乘上 $10^9$，记此时的序列为 $b_i$。此时判断两数相乘是否为整的方法就是判断其乘积是不是 $10^{18}$ 的倍数。

如何判断？首先对每个 $b_i$ 进行质因数分解。记其质因数 $2$ 的个数为 $x$，质因数 $5$ 的个数为 $y$。此时它是 $10$ 的 $\min(x,y)$ 倍。

同理，两数的乘积，我们只需要计算出 $\min(x_1+x_2,y_1+y_2)$ 就可以得出它是 $10$ 的多少倍了。

解决过程：
- 首先对每个输入的 $a_i$ 处理变成 $b_i$。然后对 $b_i$ 质因数分解，开个 map 存储 $x_i$ 和 $y_i$。
- 然后两层循环枚举每一对 $(x,y)$。记 $(x_i,y_i)$ 的个数为 $z_i$，记 $(x_j,y_j)$ 的个数为 $z_j$。
- 判断 $x_i+x_j \ge 18$ 且 $y_i+y_j \ge 18$。如果符合条件，分两种情况讨论：
- 第一种，若 $x_i \le x_j$ 且 $y_i<y_j$，那么对答案的贡献为 $z_i \times z_j$。
- 第二种，若 $x_i=x_j$ 且 $y_i=y_j$，此时相当的在若干相同的数中任选 $2$ 个，对答案的贡献为 $\displaystyle{C_{z_i}^{2}}=\cfrac{z_i(z_i-1)}{2}$。

然后我们发现我们愉快地 [TLE](https://atcoder.jp/contests/agc047/submissions/62473072) 了。

原因是我们对 $b_i$ 做了太多的对答案没有贡献的分解。事实上，我们只需要找到质因子 $2$ 和 $5$ 的个数，其他的就不用分解了。

可能有人会问，为什么对 map 的两层循环不会 T？这是因为数对 $(x,y)$ 的个数不会超过 $\log_2^{10^{13}} \times \log_{5}^{10^{13}}$ 个。

最后：记得开 long long。要不然 AtCoder 的评测机会给你一个鲜艳的 [WA](https://atcoder.jp/contests/agc047/submissions/62473119)。
### [Accepted Code](https://atcoder.jp/contests/agc047/submissions/62473766)
```cpp
#include<iostream>
#include<map>
#include<cmath>
#define ll long long
using namespace std;
typedef pair<ll,ll> pii;
const int N=2e5+10;
const ll P=1e9;
ll a,res;
double x;
int n;
map<pii,ll>m;
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%lf",&x);
		a=round(x*P);
		ll d=2,cnt2=0,cnt5=0;
		while(a%2==0){
			cnt2++;
			a>>=1;
		}
		while(a%5==0){
			cnt5++;
			a/=5;
		}
		m[make_pair(cnt2,cnt5)]++;
	} 
	for(auto i:m){
		for(auto j:m){
			if(i.first.first+j.first.first>=18&&i.first.second+j.first.second>=18){//10^18是a*b的约数 
				if(i<j) res+=i.second*j.second;
				else if(i==j) res+=i.second*(j.second-1)/2;
				//如果 i>j，那么就重复计算了 
			}
		}
	}
	printf("%lld\n",res);
	return 0;
}
```

---

### 题解 7：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：zengzidi（UID 1363092）
- 发布时间：2025-11-24 15:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/62htkd7i

这题很明显可以将所有的 $A$ 同时乘上 $10^9$，问题就变成了**正整数** $A$ 数组，求 $A_i\times A_j$ 结果为 $10^{18}$ 的倍数的下标对个数。我们都知道两数相乘，结尾的 $0$ 的个数为两数 $2$ 的因子数量之和与 $5$ 的因子数量之和的较小值。

所以我们把每个 $A$ 乘 $10^9$ 后的 $2$ 因子和 $5$ 因子分解为出来，分别记其数量为 $a$ 和 $b$。则变成了要求 $\min(a_i+a_j,b_i+b_j) \ge 18$ 的下标对个数。

我们可以写一个二维数组 $c_{i,j}$，先记 $c_{i,j}$ 是 $a$ 为 $i$ 并且 $b$ 为 $j$ 的数的个数。然后对 $c$ 进行二位后缀和。我们就可以发现含有 $i$ 的数对的个数应该是 $c_{\max(0,18-a_i),\max(0,18-b_i)}$，所以我们累加 这个值。\
但是可能会出现 $18-a_i \le a_i$ 并且 $18-b_i \le b_i$ 的情况，此时 $c_{\max(0,18-a_i),\max(0,18-b_i)}$ 记录的结果里包括了 $i$ 产生的贡献，所以要减 $1$ 来减去 $i=j$ 的不合法情况。\
最后的结果还会出现 $i>j$ 的情况，只需除 $2$ 即可。

可以发现 $a$ 和 $b$ 的最大值都很小，$c$ 数组开 $100$ 已经绰绰有余。

::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int maxn=2e5+5,mod=1e9+7;
int a2[maxn],a5[maxn],c[105][105],n,s=0;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		double aa;
		int a;
		cin>>aa;
		a=(int)((aa+0.0000000005)*(1000000000.0));//这里加 0.0000000005 是为了防止 double 的误差 
		a2[i]=0,a5[i]=0;
		while(a%2==0)a2[i]++,a/=2;
		while(a%5==0)a5[i]++,a/=5;
		c[a2[i]][a5[i]]++;
	}
	for(int i=100;i>=0;i--)for(int j=100;j>=0;j--)c[i][j]+=c[i+1][j]+c[i][j+1]-c[i+1][j+1];
	int k=0;
	for(int i=1;i<=n;i++)
	{
		int x=18-a2[i],y=18-a5[i];
		if(x<0)x=0;
		if(y<0)y=0;
		s+=c[x][y];
		if(x<=a2[i] && y<=a5[i])s--;
	}
	cout<<s/2;
	return 0;
}
```
::::

---

### 题解 8：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：#SUSPENDED#（UID 590600）
- 发布时间：2024-08-01 14:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6b7nl57m

[题目传送门](https://www.luogu.com.cn/problem/AT_agc047_a)。


## 思路

考虑将所有 $a_i$ 乘上 $10^9$，那么条件就转换成了 $a_ia_j\equiv 0\pmod {10^{18}}$，考虑求出最小的 $x$ 使得 $a_ix\equiv 0\pmod {10^{18}}$，那么 $a_ia_j\equiv 0\pmod {10^{18}}$ 当且仅当 $x\mid a_j$，显然有 $x=\frac{10^{18}}{\gcd(10^{18},a_i)}$，由于 $10$ 只有 $2,5$ 两个质因子，也就是我们只需处理这两个质因子即可，接下来随便计数即可。


```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

int n;
const int Maxn=2e5+7;
const int N=1e9;
const ll NN=1ll*N*N;
const double eps=1e-11;

ll num,a[Maxn];
int G[100][100];
ll ans;

ll kgcd(ll x,ll y){
	return !y?x:kgcd(y,x%y);
}

int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		double x;
		scanf("%lf",&x);
		ll num=llround(x*1e9);
		a[i]=num;
		ll kp=NN/kgcd(NN,a[i]);
		ll k2=0,k5=0;
		while(a[i]%2==0) k2++,a[i]/=2;
		while(a[i]%5==0) k5++,a[i]/=5;
		
		int res=0;
		for(int ir=0;ir<=k2;ir++)
			for(int jr=0;jr<=k5;jr++)
				res+=G[ir][jr];
		ans+=res;
		k2=0,k5=0;
		while(kp%2==0) k2++,kp/=2;
		while(kp%5==0) k5++,kp/=5;
		
		G[k2][k5]++;
	}
	printf("%lld",ans);
	
	
	return 0;
}

```

---

### 题解 9：题解：AT_agc047_a [AGC047A] Integer Product

- 作者：xukehg（UID 773878）
- 发布时间：2024-07-23 12:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gtvt7orb

简单题。

把一个小数变成整数的方法就是不断乘十，因此我们可以先把小数转整数，然后在计算得到的整数含有几个因数 $2$ 和因数 $5$，记录这个小数有多少个因数 $2$ 和因数 $5$（负数理解为欠了多少个因数）。于是两个数乘积为整数相当于两个数因数 $2$ 和 $5$ 的总数大于大于等于 $0$，由于小数只有 $10^4$，因此一个数拥有的因数 $2$ 的个数实际很少。

代码：
```cpp
#include <bits/stdc++.h>
#define  int long long
using namespace std;
const int N = 2e5 + 5,M = 50;

int n;
string s[N];
int num_5[N],num_2[N];
pair<int,int> find(string s){
	int len = s.size();
	int id = 0;
	bool flag = true;
	for (int i = 0;i < len;i++){
		if (s[i] == '.'){
			flag = false;
			id = i;
			break;
		}
	}
	if (flag) return make_pair(0,s.size() - 1);
	for (int i = len - 1;i >= 0;i--){
		if (s[i] != '0') return make_pair(id,i);
		if (s[i] == '.') return make_pair(0,i - 1);
	}
}
int get_num(string s,int last){
	int num = 0;
	for (int i = 0;i <= last;i++){
		if (s[i] != '.') num = num * 10 + (s[i] - '0');
	}
	return num;
}
int a[2 * M + 5][2 * M + 5];
signed main(){
	cin >> n;
	int zheng = 0;
	for (int i = 1;i <= n;i++){
		cin >> s[i];
		pair<int,int> find_i = find(s[i]); 
		if (find_i.first == 0) zheng++;
		int last = find_i.second - find_i.first;
		if (find_i.first == 0) last = 0;
		int num = get_num(s[i],find_i.second);
		num_2[i] -= last;num_5[i] -= last;
		while (num % 5 == 0) num /= 5,num_5[i]++;
		while (num % 2 == 0) num /= 2,num_2[i]++;
		a[num_5[i] + M][num_2[i] + M]++;
	}
	int sum = 0;
	int ans = 0;
	for (int i = 0;i <= 2 * M;i++){
		for (int j = 0;j <= 2 * M;j++){
			for (int k = 2 * M - i;k <= 2 * M;k++){
				for (int l = 2 * M - j;l <= 2 * M;l++){
					if (i == k && j == l){
						sum += a[i][j] * (a[i][j] - 1) / 2;
						continue;
					}
					sum += a[i][j] * a[k][l];
					ans += a[i][j] * a[k][l];
				}
			}
		}
	}
	cout << sum - ans / 2 << endl;
}

---

### 题解 10：AT_agc047_a [AGC047A] Integer Product 题解

- 作者：AsiraeM（UID 765061）
- 发布时间：2023-08-18 20:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fqqt69sb

发现当一个小数点后有 $a$ 位的数 $A$ 与一个小数点后有 $b$ 位的数 $B$ 相乘得到 $C$ 时，  
设 $i$ 和 $j$ 分别为 $A$ 和 $B$ 的因式分解中 $2$ 的次数，$k$ 和 $l$ 分别为 $A$ 和 $B$ 的因式分解中 $5$ 的次数，  
则 $C$ 小数点后的位数为 $\max(0,a+b-\min(i+j,k+l))$。  

也就是说，假设一个小数点后有 $a$ 位的数 $A$ 与一个小数点后有 $b$ 位的数 $B$ 相乘得到一个整数，  
且 $i$ 和 $j$ 分别为 $A$ 和 $B$ 的因式分解中 $2$ 的次数，$k$ 和 $l$ 分别为 $A$ 和 $B$ 的因式分解中 $5$ 的次数，  
则 $j-b\geq a-i$，$l-b\geq a-k$。  

因为 $A_i<10^{4}$，小数点后面最多不超过 $9$ 位，所以可以把每个数转成 `long long` 来存。  
分别求出每个 $A_{i}$ 的因式分解中 $2$ 和 $5$ 的次数减去小数点后面的位数（记为 $K_{i}$ 和 $L_{i}$），  
这样每个数可以看作平面直角坐标系中的一个点，给对应的位置打上标记。  

查询就是对于每个 $i$，对左下角为 $(-K_{i},-L_{i})$，右上角为 $(\infty,\infty)$ 的区域进行区间求和。用二维前缀和即可。  
可以把横纵坐标都加上一个值，避免出现下标为负的情况。当然也可以用指针。  
注意在 $A_{i}$ 为整数（也就是 $K_{i}$ 和 $L_{i}$ 都大于等于 $0$）时，会统计到自己，记得去掉。  

时间和空间复杂度都为 $O(n+\log^{2}{W})$，其中 $W$ 为 $A_{i}$ 转成 `long long` 后的最大值。  

代码：  
```cpp
//Talk is cheap.Show me the code.
#include<bits/stdc++.h>
namespace xcy{
const int MAXN=200005;
typedef long long ll;
int t[MAXN],f[MAXN],p[10]{1},s[205][205],i,j,ncnt;
ll n,k,l,ans;

inline ll fread(ll &X){X=ncnt=0;char C=getchar();while(isdigit(C))++ncnt,X=(X<<1)+(X<<3)+(C^48),C=getchar();return C;}
inline void fout(ll X){if(X<0)putchar('-'),X=-X;if(!X){putchar('0'),putchar(' ');return;}char C[25]{};ll Len=0;while(X)C[++Len]=X%10+'0',X/=10;for(;Len;--Len)putchar(C[Len]);putchar(' ');}

int mian()
{
	for(i=1;i<10;++i)p[i]=p[i-1]*10;
	fread(n);
	for(i=1;i<=n;++i)
	{
		if(fread(l)=='.')
		{
			fread(k);
			t[i]=f[i]=-ncnt;//减去小数点后的位数
			l=l*p[-t[i]]+k;//转成long long
		}
		while(!(l&1))++t[i],l>>=1;//统计因式分解中2和5的个数
		while(!(l%5))++f[i],l/=5;
		++s[t[i]+80][f[i]+35];//打标记
	}
	for(i=144;i;--i)//二维前缀和
		for(j=60;j;--j)
			s[i][j]+=s[i][j+1]+s[i+1][j]-s[i+1][j+1];
	for(i=1;i<=n;++i)ans+=s[80-t[i]][35-f[i]]-(t[i]>=0&&f[i]>=0)/*避免统计到(i,i)这样的数对*/;
	fout(ans>>1);//去重
	return 0;
}}
int main(){return xcy::mian();}
```

---

