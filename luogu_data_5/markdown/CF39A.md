# CF39A C*++ Calculations

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：64000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF39A

## 题目描述

C\*++ 语言与 C++ 十分相似。这种相似性体现在，用 C\*++ 编写的程序有时会表现出不可预测的行为，并带来完全出乎意料的效果。例如，想象一下 C\*++ 中的一个算术表达式如下（ $ expression $ 是主要术语）：

- $ expression $ ::= $ summand $ | $ expression+summand $ | $ expression-summand $
- $ summand $ ::= $ increment $ | $ coefficient $ \* $ increment $
- $ increment $ ::= a++ | ++a
- $ coefficient $ ::= 0|1|2|\ldots|1000

例如，"5\*a++-3\*++a+a++" 在 C\*++ 中就是一个合法的表达式。

因此，我们有一个由若干项通过 "+" 或 "-" 号分隔组成的和。每一项是 “a++” 或 “++a” 与某个整数系数相乘。如果系数被省略，则视为 $ 1 $。

这种和在 C\*++ 中的计算方式如下：首先依次计算所有的项，然后按照通常的算术规则进行求和。如果一项包含 "a++"，则在计算时先将变量 $ a $ 的值乘以系数，然后再将 $ a $ 的值加 $ 1 $。如果一项包含 "++a"，则操作顺序相反：先将 $ a $ 加 $ 1 $，然后乘以系数。

这些项可以按任意顺序计算，这就是为什么计算结果有时会完全不可预测！你的任务是求出该表达式可能取得的最大值。

## 输入格式

第一行输入一个整数 $ a $（$ -1000 \leq a \leq 1000 $），表示变量 $ a $ 的初始值。第二行输入一个组合型 C\*++ 表达式，表达式的项数不超过 $ 1000 $。保证表达式字符串不包含空格和制表符。

## 输出格式

输出一个整数——表达式的最大可能值。

## 样例

### 样例输入 #1

```text
1
5*a++-3*++a+a++
```

### 样例输出 #1

```text
11
```

### 样例输入 #2

```text
3
a+++++a
```

### 样例输出 #2

```text
8
```

## 提示

以第二个样例为例。初始时 $ a=3 $。假设我们首先计算第一项，然后计算第二项。第一项的值为 $ 3 $，$ a $ 的值加 $ 1 $。计算第二项时，$ a $ 再加 $ 1 $（变为 $ 5 $）。第二项的值为 $ 5 $，相加得 $ 8 $。如果我们先计算第二项，再计算第一项，那么两个项的结果都是 $ 4 $，结果也为 $ 8 $。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：CF39A C*++ Calculations

- 作者：Magnus2012（UID 1697429）
- 发布时间：2025-12-06 23:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/txyxj54w

考虑枚举做法也就是 $n$ 个项的全排列，对每个顺序模拟计算过程，记录最大值。这对数据范围小的还可以接受但本题数据范围无法接受我们全排列的时间复杂度为 $\Theta(n! \times n)$ 明显会超时。

所以我们考虑更优的做法，贪心加上排序。

我们先明确题目对于任意相邻的两项，应该谁先计算，才能使这两项的总贡献更大？

我们注意到我们计算到后面这里面的 $a$ 会越大，那么我们就有思路了。

我们先去计算系数小的然后去计算系数大的因为这样我们就可以确保利益最大化。那么我们可以把所有系数来一个排序。我们该怎么排呢？

我们定义每个项的权重为 $w$。

那么每个项的权重：$w = s \cdot c$（$s$ 为符号，$c$ 为系数）。
  
我们计算一遍权重然后排序按照排序后的计算一遍即可。

时间复杂度为 $\Theta(n \log n)$ 那么对于这道题这个做法就十分有优势了。

[aclink](https://codeforces.com/contest/39/submission/352402294)。

---

### 题解 2：题解 CF39A 【C*++ Calculations】

- 作者：chihik（UID 123802）
- 发布时间：2019-08-19 15:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8oxrkd69

## 题意简述
给你一个含变量$x$的式子，所有$x$的系数为常数，定义模糊的部分按任意次序计算。如:$a+++++a$既可以先算 $a++$ , 也可以先算$++a$。

给你$a$的初值，求算式的最大值。

样例：为了方便描述，用括号隔开
$$
a = 1~~~~~~~~~~~~~~~~
(5*a++)-(3*++a)+(a++)
$$
计算顺序为：$2,3,1$

答案为：$(5*3)-(3*2)+(2) = 11$

## 进入正题
这道题可以贪心解决，我们不难想到，系数越小，我们越先算（减法系数取负）。
下面给出证明：

#### 结论1：当系数相同时，$a++$与$++a$的顺序对答案无影响。

证明：若原式有这样一个部分：$( k*a++)~+~ (k *  ++a)$

先算前部分：$k*a+k*(a+2)$

先算后部分：$k*(a+1)+k*(a+1)$

结果是相等的，同时，$a$改变后的值也相等，证毕。

#### 结论2：当系数不同时，系数小的先算

证明：考虑4个式子：（$p~\not=~q$）
$$(p*++a)+(q*a++)$$
$$(p*++a)+(q*++a)$$
$$(p*a++)+(q*a++)$$
$$(p*a++)+(q*++a)$$

先讨论第一个式子，其余同理。

先算左式：$p*(a+1)+q*(a+1)$

先算右式：$p*(a+2)+q*a$

两式作差：$q-p$

当$q>p$，$q-p>0$，即先算左式更优，刚好是小系数。

$q<p$同理。

***
知道贪心策略后，代码实现不难，模拟求出系数与式子是$++a$还是$a++$。
最后排序算出答案。
```cpp
#include <cstdio>
#include <cstring>
#include <algorithm>
using namespace std;
#define int long long

int a,len;
int k , f;
struct node{
	int a_i , fr;
	operator < ( const node &x ) {
		return a_i < x.a_i;
	}
}c[ 100005 ];
char s[ 1000005 ];
signed main( ) {
    scanf("%lld\n",&a);scanf("%s",s);
    int len = strlen( s );
    for( int i = 0 ; i < len ; i ++ ) {
        f = 1;
        if( s[ i ] == '-' ) f = -1 , i ++;
        if( s[ i ] == '+' && ( s[ i + 1 ] != '+' || ( s[ i + 1 ] == '+' && s[ i + 2 ] == '+' ) ) ) i ++;
        if( '0' <= s[ i ] && s[ i ] <= '9' ) {
            k ++;
            while( '0' <= s[ i ] && s[ i ] <= '9' ) {
                c[ k ].a_i = c[ k ].a_i * 10 + s[ i ] - '0';
                i ++;
            }
            i ++; c[ k ].a_i *= f;
            if( s[ i ] == '+' ) c[ k ].fr = 1;
            i += 2;
        }
        else if( s[ i ] == '+' ) {
            c[ ++ k ].a_i = f;
            c[ k ].fr = 1;
            i += 2;
        }
        else if( s[ i ] == 'a' ) {
            c[ ++ k ].a_i = f;
            i += 2;
        }
    }
    /*for( int i = 1 ; i <= k ; i ++ )
    	printf("%lld %lld\n",c[ i ].a_i,c[ i ].fr);*/
    sort( c + 1 , c + k + 1 );
    int Ans = 0;
    for( int i = 1 ; i <= k ; i ++ ) {
        Ans = Ans + c[ i ].a_i * ( c[ i ].fr ? a + 1 : a );
        a ++;
    }
    printf("%lld",Ans);
    return 0;
}
```

---

### 题解 3：题解 CF39A C*++ Calculations

- 作者：XL4453（UID 223559）
- 发布时间：2021-10-05 20:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9k7xaof8

### 解题思路：

考虑贪心，将所有的系数处理出来，然后按照系数从小到大依次增加。

主要就是要证明题目中给出的式子的一般形式： $n(a++)+m(++a)$ 在 $n$ 和 $m$ 大小关系不同时的选择优先关系。

这里给出一个和其他题解不太一样的证明，可能更直观，更好理解一点：

---

不妨设 $n=p$，$m=p+q$，此时式子变形为 $p(a++)+(p+q)\times(++a)$

如果先做 $a++$，得到：$2pa+qa+2p+2q$。

反之先做 $++a$，得到：$2pa+pa+2p+q$。

立刻有上式大于下式，这样就可以得到结论了。

---
### 代码：

实现上有几个细节要注意一下。

```cpp
#include<cstdio>
#include<string>
#include<iostream>
#include<algorithm>
using namespace std;
struct str{
	int num,p;
	bool operator <(str a){
		return num<a.num;
	}
}arr[1005];
int now,tot,ans;
string a;
int main(){
	scanf("%d",&now);cin>>a;
	for(int i=0;i<a.length();i++){
		if(a[i]=='-'){
			arr[tot+1].num=-1;
			i++;
		}
		if(arr[tot+1].num==0)arr[tot+1].num=1;
		if(a[i]<='9'&&a[i]>='0'){
			int num=0;
			while(a[i]<='9'&&a[i]>='0'){
				num=num*10+a[i]-'0';
				i++;
			}
//			printf("%d*%d*",arr[tot+1].num,num);
			arr[++tot].num*=num;
//			printf("%d*",arr[tot].num);
			i++;
			if(a[i]=='+')arr[tot].p=1;//前置++ 
			else arr[tot].p=0;
			i+=2;
		}
		else{
			arr[++tot].num*=1;
			if(a[i]=='+')arr[tot].p=1;
			else arr[tot].p=0;
			i+=2;
		}
		i++;
		if(a[i]=='-')arr[tot+1].num=-1;
		else arr[tot+1].num=1;
	}
	sort(arr+1,arr+tot+1);
	for(int i=1;i<=tot;i++){
//		printf("%d ",arr[i].num);
		if(arr[i].p)now++,ans+=arr[i].num*now;
		else ans+=arr[i].num*now,now++;
	}
//	printf("\n");
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 4：Aug. 19th, 2019---C*++ Calculations题解

- 作者：Rainybunny（UID 123807）
- 发布时间：2019-08-19 16:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8v793lyk

# 贪心+模拟
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;问题看似很难下手, 我们首先发现几条算式的性质:  

- 每个变量的系数是确定, 可求的.  

- 对于每个$a$, 有唯一方案匹配为$++a$或$a++$.  

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;这样, 我们可以把算式化简. 如果我们把算式**按计算顺序**重新排列, 设有$n$项, 则原式化简为:  
![Calcul2.PNG](https://i.loli.net/2019/08/19/Fxd1w8m7Iqhjnry.png)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;其中$c_i$为第$i$项系数. 可以发现, 序列$\{a_n\}$是**单调不递减的**, 我们的目标变为了合理安排$\{c_n\}$的顺序. 这便是本题的本质: **排序不等式**.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;何为排序不等式? 对于任意两单调不增 ( 或不减 ) 数列$\{\alpha_n\}$与$\{\beta_n\}$, 有:  
![Calcul1.PNG](https://i.loli.net/2019/08/19/yfNGLJU48CQvH69.png)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;其中$p$, $q$是$1$至$n$的任意排列, $p\not=q$. 为方便记忆, 可以想成: **顺序和$\ge$乱序和$\ge$倒序和**.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;利用排序不等式, 我们只需要将$\{c_n\}$**从小到大排序**, 依次计算, 就能取得"顺序和", 也就是原式的最大值了.  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;关于代码实现, 有许多细节值得注意, 建议阅读代码 ( 不建议抄袭 ).
```cpp
#include <cstdio>
#include <vector>
#include <cstring>
#include <algorithm>

#define Int register int

using namespace std;

typedef long long int LL;

int a;
char s[1000005] = {}; // s的长度尽量长, 亲测1000以下会RE 
vector<pair<LL, bool> > Item; // Item储存各项信息: first为系数, second为a的匹配是否是"++a" 

inline void Work () {
	scanf ( "%d %s", &a, s + 1 );
	int l = strlen ( s + 1 );
	for ( Int i = 1; i <= l; ++ i ) {
		if ( s[i] == 'a' ) {
			int CoeIndx, Isback = 0;
			LL num;
			if ( i > 2 && s[i - 1] == '+' && s[i - 2] == '+' ) {
				CoeIndx = i - 3;
			} else if ( s[i + 2] == '+' && s[i + 1] == '+' ) {
				CoeIndx = i - 1, Isback = 1, s[i + 2] = '$'; // 匹配'+', 注意若为"a++", 需要标记以防止两个a所匹配的'+'出现重复 
			}
			bool Nonum = true; // 判断a前的系数被省略的情况 
			while ( CoeIndx > 1 && ( ( '0' <= s[CoeIndx - 1] && s[CoeIndx - 1] <= '9' || s[CoeIndx - 1] == '-' || s[CoeIndx - 1] == '*' ) ) ) {
				Nonum = false, -- CoeIndx; // 找到系数起始位置 
			}
			if ( Nonum ) { // 特判 
				num = ( s[CoeIndx] == '-' ) * -2 + 1;
			} else {
//				printf ( "pos: %d\n", CoeIndx );
				sscanf ( s + CoeIndx, "%lld", &num ); // sscanf的作用是, 从系数的起始位置读取一个整数, 即这个系数 
			}
//			printf ( "num: %d\n", num );
			Item.push_back ( make_pair ( num, Isback ) );
		}
	}
	sort ( Item.begin (), Item.end () ); // 默认按first排序 
	LL Ans = 0;
	for ( pair<LL, bool> k: Item ) {
//		printf ( "%d %d\n", k.first, k.second );
		Ans += k.first * ( a ++ + ! k.second ); // "a ++ +", 友好地分开了'+', 实在人性化. 可以带入数字理解 
	}
	printf ( "%lld\n", Ans );
}

int main () {
	Work ();
	return 0;
}
```

---

