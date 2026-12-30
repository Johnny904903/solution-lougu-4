# CF93B End of Exams

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF93B

## 题目描述

学生们都喜欢庆祝假期，尤其是考试结束的那一天！

尽管 Igor K. 与他的同学们不同，没有通过编程测试，但他还是决定邀请大家一起去咖啡馆，每人喝一瓶……新鲜的牛奶。当这 $m$ 个朋友进入咖啡馆时，发现菜单上有 $n$ 种不同的牛奶，因此他们点了 $n$ 瓶牛奶——每种各一瓶。已知每瓶牛奶的体积相同，都是 $w$。

牛奶送上来后，他们决定把所有的牛奶平均分到 $m$ 个杯子里，让每个人都能喝到一杯。作为没有通过测试的惩罚，Igor 被指派来分牛奶。他表示担心自己会搞混，建议这样分配：每瓶牛奶只分到不超过两个杯子里。朋友们同意了，但他们突然遇到了一个新问题——到底该怎么分才行呢？

请你帮帮他们，编写程序帮助他们尽快把牛奶分好！

注意，由于 Igor 有着无比精准的眼力和稳定的手，他能任意将一瓶牛奶中的任意分数体积倒进任意杯子。

## 输入格式

输入的唯一一行包含三个整数 $n$、$w$ 和 $m$，分别表示点了多少瓶牛奶、每瓶的体积和朋友的总数（$1 \leq n \leq 50$，$100 \leq w \leq 1000$，$2 \leq m \leq 50$）。

## 输出格式

如果存在分配方案使得每瓶牛奶只分到不超过两个杯子，输出第一行为 "YES"；否则输出 "NO"。

如果有解，则接下来输出 $m$ 行，其中第 $i$ 行描述第 $i$ 个学生杯子的内容。每行由一个或多个形如 “$b$ $v$” 的对组成，表示从第 $b$ 瓶中倒入 $v$ 单位的牛奶到第 $i$ 个杯中（$v>0$，$1\leq b \leq n$）。每行内 $b$ 必须互不相同。

如果存在多种方案，输出任意一种即可。实数 $v$ 需保留至少 6 位小数。

## 样例

### 样例输入 #1

```text
2 500 3
```

### 样例输出 #1

```text
YES
1 333.333333
2 333.333333
2 166.666667 1 166.666667
```

### 样例输入 #2

```text
4 100 5
```

### 样例输出 #2

```text
YES
3 20.000000 4 60.000000
1 80.000000
4 40.000000 2 40.000000
3 80.000000
2 60.000000 1 20.000000
```

### 样例输入 #3

```text
4 100 7
```

### 样例输出 #3

```text
NO
```

### 样例输入 #4

```text
5 500 2
```

### 样例输出 #4

```text
YES
4 250.000000 5 500.000000 2 500.000000
3 500.000000 1 500.000000 4 250.000000
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：CF93B

- 作者：Feyn（UID 302383）
- 发布时间：2022-08-25 16:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mgihlcmv

[link](https://www.luogu.com.cn/problem/CF93B?contestId=82109)

按照原文的输入格式，$n$ 应该是饮料杯数，$w$ 是每杯饮料的容量，$m$ 是人数。有一点误导，但看样例应该就可以理解了。

先对人数和饮料数的大小关系分类讨论，当人少饮料多时，显然每个人会分到超过已被饮料，这样一来我们就可以考虑从前向后分配每一瓶饮料，当前这个人填满了就换下一个即可。由于每个人分到了不少于一瓶，所以这个人不可能在分他获得的第一瓶饮料时就被填满，所以每瓶饮料不会被超过两个人分，构造合法。

然后就是人多饮料少的情况。因为希望尽量减少每瓶饮料的分配人数，所以可以考虑先让 $n$ 个人从每瓶饮料中拿走该拿的部分，于是剩下的 $m-n$ 个人需要分 $n$ 瓶喝过的饮料。由于每瓶饮料已经被一个人喝过的，所以每瓶残存的饮料只能被一个人喝，也就是 $m-n|n$，由于具有倍数关系，显然有 $\gcd(m-n,n)=m-n$。而知周所众，$\gcd(m,n)=\gcd(m-n,n)=m-n$，于是我们需要做的就是求出人数和饮料数的最大公倍数，然后判断和两个数的差是否相等即可。

要卡一下精度，毕竟 CF 上的数据都是被百般 Hack 后的产物……

```cpp
#include<bits/stdc++.h>
//#define feyn
#define ss sss
const double eps=1e-9;
using namespace std;
inline void read(int &wh){
    wh=0;int f=1;char w=getchar();
    while(w<'0'||w>'9'){if(w=='-')f=-1;w=getchar();}
    while(w<='9'&&w>='0'){wh=wh*10+w-'0';w=getchar();}
    wh*=f;return;
}

inline int gcd(int s1,int s2){
	return s2==0?s1:gcd(s2,s1%s2);
}
int m,n,num;

signed main(){
	
	#ifdef feyn
	freopen("in.txt","r",stdin);
	#endif
	
	read(m);read(n);read(num);
	double ss=(double)m*n/num;
	if(num>m&&m+gcd(m,num)!=num){
		printf("NO\n");return 0;
	}
	printf("YES\n");
	if(num<=m){
		double want=ss,val=n;int pl=1,wh=1;
		while(wh<=num){
			double now=min(want,val);
			printf("%d %.10f ",pl,now);
			val-=now;want-=now;
			if(want<eps){wh++;want=ss;putchar('\n');}
			if(val<eps)pl++,val=n;
		}
	}
	else{
		for(int i=1;i<=m;i++)printf("%d %.10f\n",i,ss);
		int turn=m/(num-m);
		for(int i=1;i<=num-m;i++){
			for(int j=1;j<=turn;j++)printf("%d %.10f ",(i-1)*turn+j,n-ss);
			putchar('\n');
		}
	}
	
	return 0;
}
```

---

### 题解 2：题解：CF93B End of Exams

- 作者：nick_zha（UID 479716）
- 发布时间：2026-06-22 11:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ea6x9148

### 思路

显然 $w$ 并不影响划分方案。

我们把 $n$ 瓶牛奶排成一行，并设 $x_i = \frac{i \cdot n}{m}\ (1\le i\le m-1)$，若 $x_i$ 和 $x_{i+1}$ 都不是整数，且 $\lfloor x_i\rfloor = \lfloor x_{i+1}\rfloor$，则第 $i$ 和 $i + 1$ 刀必定落在同一瓶牛奶的内部，不合法。反之，若没有这样的相邻对，则每瓶牛奶至多被切一刀，方案存在。

当存在解时，每个杯子 $i$ 需要从各个瓶子中收集牛奶。杯子 $i$ 的范围为 $\big((i-1)s,\ i s\big)$，瓶子 $j$ 的范围为 $\big((j-1)w,\ jw\big)$。两个区间的交集长度就是瓶子 $j$ 应倒入杯子 $i$ 的体积。 直接 $\mathcal{O}(nm)$ 枚举即可。

### Code

```cpp
#include <bits/stdc++.h>
#define int long long
const double eps = 1e-9;
using namespace std;
signed main() {
	int n, w, m;
	cin >> n >> w >> m;
	bool ok = true;
	for (int i = 1; i <= m - 2; i++) {
		int a = i * n, b = a + n;         
		if (a % m != 0 && b % m != 0) {     
			if (a / m == b / m) {           
				ok = false;
				break;
			}
		}
	}
	if (!ok) {
		cout << "NO\n";
		return 0;
	}
	cout << "YES\n";
	double siz = 1.0 * n * w / m;             
	for (int i = 1; i <= m; i++) {
		vector<pair<int, double>> ans;
		for (int j = 1; j <= n; j++) {
			double l = max((i - 1) * siz, 1.0 * (j - 1) * w);
			double r = min(i * siz, 1.0 * j * w);
			if (r > l + eps) ans.emplace_back(j, r - l);
		}
		for (auto &[l, r] : ans) {
			cout << l << " " << fixed << setprecision(6) << r << ' ';
		}
		printf("\n");
	}
	return 0;
}
```

---

### 题解 3：题解：CF93B End of Exams

- 作者：ran_qwq（UID 743048）
- 发布时间：2025-02-20 19:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1x3t3y13

首先 $w$ 对方案不影响。

有一种显然的构造：尽量使得一瓶饮料的划分次数不超过 $1$。把饮料排成一列，对于 $i\in[1,m)$，在 $\dfrac{in}m$ 的位置分开，然后第 $i$ 个人获得 $[\dfrac{(i-1)n}m,\dfrac{in}m]$ 的部分。如果无法划分则无解。

注意下精度。

```cpp
int n,w,m; ldb a[N];
void QwQ() {
	n=rd(),w=rd(),m=rd();
	for(int i=1;i<=m;i++) a[i]=1.*i*n/m;
	for(int i=1;i<=m;i++) if(ceil(a[i])==ceil(a[i-1])&&floor(a[i])==floor(a[i-1])) return puts("NO"),void();
	puts("YES");
	for(int i=1;i<=m;i++)
		if(ceil(a[i])-floor(a[i-1])==1) printf("%d %.6Lf\n",(int)ceil(a[i]),(a[i]-a[i-1])*w);
		else {
			int st,ed;
			if(floor(a[i-1])!=a[i-1]) printf("%d %.6Lf ",st=(int)ceil(a[i-1]),(ceil(a[i-1])-a[i-1])*w);
			else st=a[i-1];
			if(ceil(a[i])!=a[i]) printf("%d %.6Lf ",ed=(int)ceil(a[i]),(a[i]-floor(a[i]))*w);
			else ed=a[i]+1;
			for(int i=st+1;i<ed;i++) printf("%d %.6Lf ",i,(ldb)w);
			puts("");
		}
}
```

---

